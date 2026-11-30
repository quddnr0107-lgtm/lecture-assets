#!/usr/bin/env python3
"""Lease-bound recovery transport for A's existing, reviewed generation-2 SVGs.

No lecture is published, no draft is sealed, no other branch is changed.
The existing dedicated raster workflow supplies the renderer and Git transport.
"""
import datetime as dt
import hashlib
import io
import json
import pathlib
import re
import subprocess
import tempfile
from PIL import Image, ImageChops

ROOT = pathlib.Path(__file__).resolve().parents[2]
SUB = "military-service-act/"
REQUEST = SUB + "production-evidence/exam80-generation-2/draft-batches/render-request-20261127.json"
CONTROL = SUB + "parallel/workers/A/control.json"
BRANCH = "work/ms-exam80-a-20261129"
PREFIX = SUB + "parallel/results/A/"
EPOCH = "exam80-ms-parallel-v1-20261129"
BASIS = "bf68691d04f95eff7dd32466abd15c49a68fd5ba1bca938f99d1032ac59dd6ee"
SOURCE = "ca55be300f0280bb52e874eb93c540ca76c5c16f"

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def git(*args, cwd=ROOT):
    return subprocess.check_output(["git", "-C", str(cwd), *args])

def read_at(ref, path):
    return git("show", ref + ":" + path)

def json_at(ref, path):
    return json.loads(read_at(ref, path))

def fetch_head(branch):
    git("fetch", "--no-tags", "origin", "refs/heads/" + branch)
    return git("rev-parse", "FETCH_HEAD").decode().strip()

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def git_blob(data):
    return hashlib.sha1(("blob %d\0" % len(data)).encode() + data).hexdigest()

def iso_now():
    return dt.datetime.now(dt.timezone.utc)

def guard(request):
    require(request["worker_id"] == "A" and request["branch"] == BRANCH, "A only")
    require(request["epoch"] == EPOCH and request["generation"] == 2 and request["source_basis_sha256"] == BASIS and request["source_commit"] == SOURCE, "request identity")
    require(re.fullmatch(r"A-[A-Za-z0-9-]+", request["request_id"]), "request id")
    main = fetch_head("main")
    plan = json_at(main, SUB + "parallel/plan.json")
    queue = json_at(main, SUB + "production-queue.json")
    idx = json_at(main, SUB + "script-sources-exam80.json")
    require(json_at(main, REQUEST).get("parallel_transport") == request, "request superseded")
    require(plan["status"] == "active" and plan["orchestration_epoch"] == EPOCH and plan["content_generation"] == 2 and plan["source_basis_sha256"] == BASIS and plan["source_commit"] == SOURCE, "plan changed")
    worker = next(w for w in plan["workers"] if w["id"] == "A")
    require(worker["branch"] == BRANCH and worker["control_path"] == CONTROL and worker["result_root"] == PREFIX.rstrip("/") and worker["lecture_number_start"] == 1 and worker["lecture_number_end"] == 42, "ownership changed")
    require(queue["generation"] == 2 and queue["source_basis_sha256"] == BASIS and idx["source_commit"] == SOURCE, "source basis changed")
    head = fetch_head(BRANCH)
    require(head == request["branch_head"], "A branch HEAD changed")
    ctrl = json_at(head, CONTROL)
    require(ctrl["lease_token"] == request["lease_token"] and ctrl["orchestration_epoch"] == EPOCH and ctrl["status"] == "active", "lease lost")
    require(dt.datetime.fromisoformat(ctrl["expires_at"].replace("Z", "+00:00")) > iso_now(), "lease expired")
    jobs = {j["lecture_id"]: j for j in queue["jobs"]}
    sources = {s["lecture_id"]: s for s in idx["lectures"]}
    require(1 <= len(request["checkpoint_paths"]) <= 4, "bounded request")
    seen = set()
    items = []
    for path in request["checkpoint_paths"]:
        match = re.fullmatch(re.escape(PREFIX) + r"(MS-\d{3})/([A-Za-z0-9-]+)/draft\.json", path)
        require(match is not None, "checkpoint path")
        lecture = match.group(1)
        require(1 <= int(lecture[3:]) <= 42 and lecture in ctrl["claimed_lecture_ids"] and lecture not in seen, "lecture lease")
        seen.add(lecture)
        job, src = jobs[lecture], sources[lecture]
        require(job["status"] == "pending" and job["partition_id"] == "A", "lecture no longer pending")
        draft = json_at(head, path)
        require(draft["worker_id"] == "A" and draft["lecture_id"] == lecture and draft["orchestration_epoch"] == EPOCH and draft["generation"] == 2 and draft["source_basis_sha256"] == BASIS and draft["source_commit"] == SOURCE and draft["full_script_read"] is True, "draft identity")
        require(draft["script_path"] == src["path"] == job["source"]["path"] and draft["script_git_blob_sha"] == src["script_git_blob_sha"] == job["source"]["script_git_blob_sha"], "source identity")
        require(draft["ready_to_integrate"] is False and draft["visual_qa"]["contact_sheet_reviewed"] is True, "draft review evidence")
        changes = {f["staging_path"]: f for f in draft["file_changes"]}
        parent = path.rsplit("/", 1)[0] + "/"
        for svg_path, f in changes.items():
            if not svg_path.endswith(".svg"):
                continue
            name = svg_path.removeprefix(parent)
            require(re.fullmatch(re.escape(lecture) + r"-D\d{2,3}-editorial-v1\.svg", name) is not None, "SVG path")
            require(f["remote_verified"] is True and f["local_render_verified"] is True, "SVG review")
            webp = changes[svg_path[:-4] + ".webp"]
            require(webp["remote_verified"] is False and webp["local_render_verified"] is True, "only pending raster")
            expected_target = SUB + "lesson-" + lecture[3:] + "/diagrams/" + name
            require(f["target_path"] == expected_target and webp["target_path"] == expected_target[:-4] + ".webp", "target identity")
            data = read_at(head, svg_path)
            require(sha256(data) == f["after_sha256"] and git_blob(data) == f["git_blob_sha"] and len(data) == f["bytes"], "SVG hash")
            items.append((lecture, path, src, name, data, f, webp))
    require(1 <= len(items) <= 20, "bounded image count")
    return head, main, items

def run(request, validate_only=False):
    head, main, items = guard(request)
    if validate_only:
        return
    with tempfile.TemporaryDirectory(prefix="ms-raster-") as tmp:
        work = pathlib.Path(tmp) / "work"
        git("worktree", "add", "--detach", str(work), head)
        try:
            receipts = {}
            paths = []
            for n, (lecture, checkpoint, src, name, data, f, old_webp) in enumerate(items):
                rel = PREFIX + lecture + "/" + request["request_id"] + "/"
                out_dir = work / rel
                out_dir.mkdir(parents=True, exist_ok=True)
                svg, webp = out_dir / name, out_dir / (name[:-4] + ".webp")
                require(not svg.exists() and not webp.exists(), "immutable output exists")
                svg.write_bytes(data)
                png = pathlib.Path(tmp) / ("%d.png" % n)
                subprocess.run(["inkscape", str(svg), "--export-type=png", "--export-filename=" + str(png), "--export-width=1600", "--export-height=1120"], check=True)
                with Image.open(png) as im:
                    require(im.size == (1600, 1120), "PNG dimensions")
                    reference = im.convert("RGB")
                    reference.save(webp, "WEBP", lossless=True, method=6)
                raw = webp.read_bytes()
                require(raw[:4] == b"RIFF" and raw[8:16] == b"WEBPVP8L", "not lossless WebP")
                with Image.open(io.BytesIO(raw)) as im:
                    require(im.size == (1600, 1120) and im.format == "WEBP", "WebP dimensions")
                    require(ImageChops.difference(reference, im.convert("RGB")).getbbox() is None, "decoded pixel mismatch")
                paths.extend([rel + svg.name, rel + webp.name])
                receipt = receipts.setdefault(lecture, {"schema_version": 1, "worker_id": "A", "request_id": request["request_id"], "epoch": EPOCH, "generation": 2, "source_basis_sha256": BASIS, "source_commit": SOURCE, "script_path": src["path"], "script_git_blob_sha": src["script_git_blob_sha"], "source_checkpoint": checkpoint, "source_branch_head": head, "base_main_commit": main, "lease_token": request["lease_token"], "status": "remote_raster_requires_visual_review", "ready_to_integrate": False, "files": []})
                receipt["files"].append({"diagram_id": f["diagram_id"], "svg_path": rel + svg.name, "svg_sha256": sha256(data), "svg_git_blob_sha": git_blob(data), "webp_path": rel + webp.name, "webp_sha256": sha256(raw), "webp_git_blob_sha": git_blob(raw), "webp_bytes": len(raw), "previous_local_webp_sha256": old_webp["after_sha256"], "same_as_previous_local_bytes": sha256(raw) == old_webp["after_sha256"], "dimensions": [1600, 1120], "lossless": True, "decoded_pixel_match": True})
            for lecture, receipt in receipts.items():
                rel = PREFIX + lecture + "/" + request["request_id"] + "/raster-receipt.json"
                receipt["rendered_at"] = iso_now().isoformat()
                require(not (work / rel).exists(), "receipt exists")
                (work / rel).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                paths.append(rel)
            git("add", "--", *paths, cwd=work)
            staged = git("diff", "--cached", "--name-only", cwd=work).decode().splitlines()
            require(set(staged) == set(paths), "unexpected staged files")
            git("-c", "user.name=github-actions[bot]", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com", "commit", "-m", "Recover A draft rasters under active lease " + request["request_id"], cwd=work)
            guard(request)
            remote = git("ls-remote", "origin", "refs/heads/" + BRANCH).decode().split()[0]
            require(remote == head, "branch changed before push")
            # Normal non-forced push: concurrent advances are rejected.
            git("push", "origin", "HEAD:refs/heads/" + BRANCH, cwd=work)
            print("A raster transport complete: %d pages; visual review and sealing still required" % len(items))
        finally:
            git("worktree", "remove", str(work))

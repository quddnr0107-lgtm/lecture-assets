#!/usr/bin/env python3
"""Lease-bound recovery transport for fixed-owner reviewed generation-2 SVGs.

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

def target_blob(ref, path):
    result = subprocess.run(["git", "-C", str(ROOT), "ls-tree", ref, "--", path], check=True, capture_output=True, text=True).stdout.strip()
    if not result:
        return None
    meta, actual = result.split("\t", 1)
    require(actual == path and meta.split()[1] == "blob", "target is not a blob")
    return meta.split()[2]

def identity(draft, worker_id, lecture, src):
    require(draft["worker_id"] == worker_id and draft["lecture_id"] == lecture and draft["orchestration_epoch"] == EPOCH and draft["generation"] == 2 and draft["source_basis_sha256"] == BASIS and draft["source_commit"] == SOURCE, "draft identity")
    require(draft["script_path"] == src["path"] and draft["script_git_blob_sha"] == src["script_git_blob_sha"], "draft source identity")
    require(draft["ready_to_integrate"] is False, "only unsealed draft recovery")

def reviewed_changes(head, path, draft, worker_id, lecture, src, prefix):
    identity(draft, worker_id, lecture, src)
    if path.endswith("/raster-recovery-request.json"):
        require(worker_id == "C" and draft["status"] == "verified_input_waiting_for_coordinator_transport" and draft["pinned_source_fulltext_retrieved"] is True, "C preflight")
        qa = draft["visual_qa"]
        require(qa["local_rerender_pixel_match"] is True and qa["lossless_webp"] is True and qa["dimensions"] == [1600, 1120], "C preflight raster review")
        checkpoint = draft["checkpoint_path"]
        require(re.fullmatch(re.escape(prefix + lecture + "/") + r"[A-Za-z0-9-]+/bundle\.json", checkpoint), "C checkpoint path")
        original = read_at(head, checkpoint)
        require(git_blob(original) == draft["checkpoint_git_blob_sha"] and read_at(draft["checkpoint_commit"], checkpoint) == original, "C checkpoint hash")
        old = json.loads(original)
        identity(old, worker_id, lecture, src)
        require(old["full_script_read"] is True and old["visual_qa"]["lossless_pixel_match"] is True and old["visual_qa"]["size"] == [1600, 1120] and bool(old["visual_qa"]["contact_sheet_review"]), "C original review")
        originals = {x["staging_path"]: x for x in old["file_changes"] + old["pending_raster_changes"]}
        changes = []
        for page in draft["files"]:
            svg = originals[page["svg_staging_path"]]
            webp = originals[page["svg_staging_path"][:-4] + ".webp"]
            require(page["remote_svg_git_blob_verified"] is True and page["local_rerender_pixel_match"] is True, "C page review")
            require(svg["after_sha256"] == page["svg_sha256"] and svg["git_blob_sha"] == page["svg_git_blob_sha"] and svg["bytes"] == page["svg_bytes"] and svg["target_path"] == page["svg_target_path"], "C SVG checkpoint identity")
            require(webp["after_sha256"] == page["previous_local_webp_sha256"] and webp["bytes"] == page["previous_local_webp_bytes"] and webp["target_path"] == page["webp_target_path"], "C WebP checkpoint identity")
            changes.extend([svg, webp])
        require(len(changes) == len(originals), "C complete checkpoint recovery")
        return checkpoint, changes
    require(draft["full_script_read"] is True, "full source not reviewed")
    qa = draft["visual_qa"]
    if qa.get("contact_sheet_reviewed") is True:
        require(qa.get("dimensions") == [1600, 1120] and (qa.get("local_lossless_webp") is True or qa.get("webp_lossless") is True) and (qa.get("pixel_match") is True or qa.get("webp_pixel_equal") is True or qa.get("local_pixel_match") is True), "paired draft raster review")
    elif worker_id == "A":
        require(qa.get("dimensions") == [1600, 1120] and ((qa.get("actual_webp_visual_review") is True or qa.get("actual_local_webp_contact_review") is True) and qa.get("lossless") is True and qa.get("exact_pixel_match_to_inkscape_render") is True or qa.get("preview_inspected") is True and qa.get("lossless_webp") is True and qa.get("local_pixel_equal") is True), "A historical draft raster review")
    else:
        raise RuntimeError("unrecognized visual evidence; normalize in owner branch")
    return path, draft["file_changes"]

def guard(request):
    worker_id = request["worker_id"]
    ranges = {"A": (1, 42), "B": (43, 84), "C": (85, 125), "D": (126, 166)}
    require(worker_id in ranges, "unknown worker")
    start, end = ranges[worker_id]
    branch = "work/ms-exam80-" + worker_id.lower() + "-20261129"
    control = SUB + "parallel/workers/" + worker_id + "/control.json"
    prefix = SUB + "parallel/results/" + worker_id + "/"
    require(request["branch"] == branch, "worker branch")
    require(request["epoch"] == EPOCH and request["generation"] == 2 and request["source_basis_sha256"] == BASIS and request["source_commit"] == SOURCE, "request identity")
    require(re.fullmatch(worker_id + r"-[A-Za-z0-9-]+", request["request_id"]), "request id")
    main = fetch_head("main")
    plan = json_at(main, SUB + "parallel/plan.json")
    queue = json_at(main, SUB + "production-queue.json")
    idx = json_at(main, SUB + "script-sources-exam80.json")
    audit = json_at(main, SUB + "script-alignment-audit-exam80.json")
    require(json_at(main, REQUEST).get("parallel_transport") == request, "request superseded")
    require(plan["status"] == "active" and plan["orchestration_epoch"] == EPOCH and plan["content_generation"] == 2 and plan["source_basis_sha256"] == BASIS and plan["source_commit"] == SOURCE, "plan changed")
    worker = next(w for w in plan["workers"] if w["id"] == worker_id)
    require(worker["branch"] == branch and worker["control_path"] == control and worker["result_root"] == prefix.rstrip("/") and (worker["lecture_number_start"], worker["lecture_number_end"]) == (start, end), "ownership changed")
    require(queue["generation"] == 2 and queue["source_basis_sha256"] == BASIS and idx["source_commit"] == SOURCE and audit["source_commit"] == SOURCE, "source basis changed")
    head = fetch_head(branch)
    require(head == request["branch_head"], "worker branch HEAD changed")
    ctrl = json_at(head, control)
    require(ctrl["worker_id"] == worker_id and ctrl["lease_token"] == request["lease_token"] and ctrl["orchestration_epoch"] == EPOCH and ctrl["status"] == "active", "lease lost")
    require(dt.datetime.fromisoformat(ctrl["expires_at"].replace("Z", "+00:00")) > iso_now(), "lease expired")
    jobs = {j["lecture_id"]: j for j in queue["jobs"]}
    sources = {s["lecture_id"]: s for s in idx["lectures"]}
    require(1 <= len(request["checkpoint_paths"]) <= 4, "bounded request")
    seen = set()
    items = []
    for path in request["checkpoint_paths"]:
        match = re.fullmatch(re.escape(prefix) + r"(MS-\d{3})/([A-Za-z0-9-]+)/(draft\.json|raster-recovery-request\.json)", path)
        require(match is not None, "checkpoint path")
        lecture = match.group(1)
        require(start <= int(lecture[3:]) <= end and lecture in ctrl["claimed_lecture_ids"] and lecture not in seen, "lecture lease")
        seen.add(lecture)
        job, src = jobs[lecture], sources[lecture]
        require(job["status"] == "pending" and job["partition_id"] == worker_id and job["source"]["path"] == src["path"] and job["source"]["script_git_blob_sha"] == src["script_git_blob_sha"], "lecture/source no longer pending")
        draft = json_at(head, path)
        checkpoint, raw_changes = reviewed_changes(head, path, draft, worker_id, lecture, src, prefix)
        changes = {f["staging_path"]: f for f in raw_changes}
        require(len(changes) == len(raw_changes) and len(changes) % 2 == 0 and len(changes) > 0, "unique paired files")
        parent = checkpoint.rsplit("/", 1)[0] + "/"
        count = 0
        for svg_path, f in changes.items():
            if not svg_path.endswith(".svg"):
                continue
            require(svg_path.startswith(parent), "SVG staging parent")
            name = svg_path.removeprefix(parent)
            require(re.fullmatch(re.escape(lecture) + r"-D\d{2,3}-editorial-v1\.svg", name) is not None, "SVG path")
            webp = changes[svg_path[:-4] + ".webp"]
            require(not any(f.get(k) is False for k in ("remote_verified", "remote_stored", "remote_saved", "local_render_verified")), "SVG review")
            require(not any(webp.get(k) is True for k in ("remote_verified", "remote_stored", "remote_saved", "remote_present")) and webp.get("local_render_verified") is not False, "only pending raster")
            expected_target = SUB + "lesson-" + lecture[3:] + "/diagrams/" + name
            require(f["target_path"] == expected_target and webp["target_path"] == expected_target[:-4] + ".webp", "target identity")
            require(target_blob(main, f["target_path"]) == f["before_git_blob_sha"] and target_blob(main, webp["target_path"]) == webp["before_git_blob_sha"], "main target changed")
            data = read_at(head, svg_path)
            blob = f.get("git_blob_sha") or f.get("after_git_blob_sha") or f.get("remote_git_blob_sha")
            require(sha256(data) == f["after_sha256"] and git_blob(data) == blob and len(data) == f["bytes"], "SVG hash")
            require(re.fullmatch(r"[a-f0-9]{64}", webp["after_sha256"]) and webp["bytes"] > 0, "prior local WebP evidence")
            f = {**f, "diagram_id": name[:-4]}
            items.append((lecture, path, src, name, data, f, webp))
            count += 1
        require(count * 2 == len(changes), "all files paired")
    require(1 <= len(items) <= 20, "bounded image count")
    return head, main, items

def run(request, validate_only=False):
    head, main, items = guard(request)
    worker_id = request["worker_id"]
    branch = request["branch"]
    prefix = SUB + "parallel/results/" + worker_id + "/"
    if validate_only:
        return
    with tempfile.TemporaryDirectory(prefix="ms-raster-") as tmp:
        work = pathlib.Path(tmp) / "work"
        git("worktree", "add", "--detach", str(work), head)
        try:
            receipts = {}
            paths = []
            for n, (lecture, checkpoint, src, name, data, f, old_webp) in enumerate(items):
                rel = prefix + lecture + "/" + request["request_id"] + "/"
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
                receipt = receipts.setdefault(lecture, {"schema_version": 1, "worker_id": worker_id, "request_id": request["request_id"], "epoch": EPOCH, "generation": 2, "source_basis_sha256": BASIS, "source_commit": SOURCE, "script_path": src["path"], "script_git_blob_sha": src["script_git_blob_sha"], "source_checkpoint": checkpoint, "source_branch_head": head, "base_main_commit": main, "lease_token": request["lease_token"], "status": "remote_raster_requires_visual_review", "ready_to_integrate": False, "files": []})
                receipt["files"].append({"diagram_id": f["diagram_id"], "svg_path": rel + svg.name, "svg_sha256": sha256(data), "svg_git_blob_sha": git_blob(data), "webp_path": rel + webp.name, "webp_sha256": sha256(raw), "webp_git_blob_sha": git_blob(raw), "webp_bytes": len(raw), "previous_local_webp_sha256": old_webp["after_sha256"], "same_as_previous_local_bytes": sha256(raw) == old_webp["after_sha256"], "dimensions": [1600, 1120], "lossless": True, "decoded_pixel_match": True})
            for lecture, receipt in receipts.items():
                rel = prefix + lecture + "/" + request["request_id"] + "/raster-receipt.json"
                receipt["rendered_at"] = iso_now().isoformat()
                require(not (work / rel).exists(), "receipt exists")
                (work / rel).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                paths.append(rel)
            git("add", "--", *paths, cwd=work)
            staged = git("diff", "--cached", "--name-only", cwd=work).decode().splitlines()
            require(set(staged) == set(paths), "unexpected staged files")
            git("-c", "user.name=github-actions[bot]", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com", "commit", "-m", "Recover " + worker_id + " draft rasters under active lease " + request["request_id"], cwd=work)
            guard(request)
            remote = git("ls-remote", "origin", "refs/heads/" + branch).decode().split()[0]
            require(remote == head, "branch changed before push")
            # Normal non-forced push: concurrent advances are rejected.
            git("push", "origin", "HEAD:refs/heads/" + branch, cwd=work)
            print("%s raster transport complete: %d pages; visual review and sealing still required" % (worker_id, len(items)))
        finally:
            git("worktree", "remove", str(work))

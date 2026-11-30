# 병역법 제80회 병렬 예약 작업

이 문서는 사용자의 2026-11-29 요청에 따라 기존 병역법 도식 예약을 4개 고정 구간으로 나눈 실행 계약입니다. 내용 기준 generation 2와 원고 기준은 변경하지 않습니다.

## 담당 범위

| 구간 | 강의 | 제작 브랜치 | 역할 |
|---|---|---|---|
| A | 1~42강 | `work/ms-exam80-a-20261129` | 자기 구간 제작 + 전체 결과 단독 통합 |
| B | 43~84강 | `work/ms-exam80-b-20261129` | 자기 구간 제작·검수·결과 저장 |
| C | 85~125강 | `work/ms-exam80-c-20261129` | 자기 구간 제작·검수·결과 저장 |
| D | 126~166강 | `work/ms-exam80-d-20261129` | 자기 구간 제작·검수·결과 저장 |

전체 166강이 정확히 한 구간에 속합니다. 기존 완료 강의·초안·근거는 보존하며, 다른 구간을 임의로 가져오지 않습니다. 각 예약은 매시간 45분 38초(Asia/Seoul)에 예약되어 있습니다. 첫 병렬 예약 시각은 2026-11-29 18:45:38입니다. 실제 시작 시각이나 4배 제작 속도를 보증하는 값은 아닙니다.

항상 **최신 main의 [plan.json](plan.json)**을 먼저 읽습니다. 작업 브랜치에 복사된 오래된 계획을 기준으로 삼지 않습니다. 현 orchestration_epoch는 `exam80-ms-parallel-v1-20261129`입니다. 대본 generation과 병렬 작업 epoch는 별도 값입니다.

## 실행과 점유

1. main의 계획·generation·source_basis·해당 원고 path/blob과 자기 구간을 확인합니다. 완료 및 자기 브랜치의 통합대기 결과는 재제작하지 않습니다.
2. 자기 브랜치의 `military-service-act/parallel/workers/<A|B|C|D>/control.json`에 원격 임대를 획득합니다. control이 없으면 최신 branch HEAD를 expected_sha로 사용하는 원자 commit으로 최초 점유를 만듭니다.
3. control에 owner_run_id, orchestration_epoch, lease_token, claimed_at, heartbeat_at, expires_at, claimed_lecture_ids를 기록합니다. 임대는 45분이며 15분 이내 간격 및 저장 직전 갱신합니다.
4. 유효한 다른 owner의 임대가 있으면 중복 제작하지 않습니다. 만료 후 인계도 새 토큰과 expected_sha로 합니다. 점유 토큰을 잃은 실행은 저장·통합을 중단합니다. force push는 금지합니다.
5. 하위 작업자는 자기 구간의 서로 다른 강의만 맡깁니다. 실제 진행 중인 강의만 claimed_lecture_ids에 넣습니다. 한 강의가 보류돼도 자기 구간의 다음 가능한 강의를 진행합니다.

브랜치가 없거나 원격 점유를 검증할 수 없으면 생산을 시작하지 말고 구체 원인을 기록합니다. 로컬 파일 잠금만으로 다른 예약을 막았다고 간주하지 않습니다.

## 결과 제출

각 제작자는 자기 브랜치의 `military-service-act/parallel/results/<구간>/MS-NNN/<run_id>/`에 강의별 결과와 `bundle.json`을 저장합니다. 다른 구간이나 main의 공용 파일은 수정하지 않습니다.

bundle에는 계획에 지정한 필드, 원고 전문 대조 근거, base_main_commit, 원고 blob, source_basis, epoch, 임대 토큰과 봉인 시각, 파일별 최종 경로/before blob/after SHA256/바이트 수, 편집 데이터 fragment, 실제 렌더·시각검수 근거를 넣습니다. 승인 디자인은 1600×1120 SVG와 무손실 WebP입니다. 비공개 대본 전문·인증정보는 공개하지 않습니다.

파일과 bundle을 유효한 임대 안에서 봉인하고 commit SHA를 기록한 결과만 ready_to_integrate입니다. 봉인된 경로는 덮어쓰지 않고 수정본은 새로운 경로로 추가합니다. 공용 JSON 전체를 오래된 복사본으로 제출하지 않습니다. 기존 자산 재사용만으로 완료하는 경우도 원고 전문·기존 도식 대응과 추가가 필요 없는 이유가 있어야 합니다.

## 단일 통합자 A

A는 새 제작보다 도착한 결과 통합을 먼저 처리하고 실행 중·종료 전에도 준비된 결과를 확인합니다. 자기 1~42강 외에는 새 제작을 맡지 않습니다.

- 최신 main의 epoch·고정 소유권·원고 기준과 봉인된 bundle commit/해시, 제작 임대, 검수 근거, target before blob을 확인합니다.
- 생성 당시 유효 임대에서 봉인된 bundle은 임대가 종료된 후에도 통합할 수 있습니다. 현재 A의 통합 임대는 유효해야 합니다.
- 해당 강의의 최소 파일·편집 fragment만 현재 main에 반영합니다. 작업 브랜치 전체 merge는 하지 않습니다.
- 큐·공용 편집 데이터·전체 및 강의별 manifest·README·갤러리·검수 기록은 A만 현재 main을 기준으로 갱신합니다.
- 예상 main HEAD와 force=false로 원자 반영합니다. 충돌하거나 before blob이 바뀌면 새 변경을 다시 대조하고 다른 과목 변경을 보존합니다.
- 공개 파일·해시·목록을 다시 읽고 확인한 결과만 completed로 기록합니다. 소비한 bundle의 commit/path/hash와 publication commit을 근거에 남깁니다.

## 종료 조건

B/C/D는 자기 범위의 모든 강의가 main 완료 상태로 확인된 후 자기 예약만 종료합니다. 통합대기·보류는 완료가 아닙니다. A는 자기 42강이 끝나도 통합을 계속하며 전체 166강의 최종 검수·공개 확인 후 자기 예약을 종료합니다. 외부 법령으로 새 작업을 채우지 않습니다.

다른 과목, 사진·음성·303편 영상 제작, 실제 강의 사이트 및 23시 영상 배포 예약은 별도 작업입니다.

## 원격 WebP 복구 인계 (2026-11-30)

기존 `military-service-act/tools/parallel_raster_transport.py`를 고정 소유자 A/B/C/D 검증으로 확장했다. 공용 요청 파일 및 main 변경 권한은 여전히 A만 갖는다. 이는 원격 렌더·저장 경로이며 자동 봉인 또는 공개 권한이 아니다. B/C/D 실제 성공은 각각의 원격 실행 및 파일 재조회 이후에만 기록한다.

- 각 제작자는 자기 임대를 획득한 상태에서 1~4개 강의(합계 1~20장)의 검수 완료 체크포인트를 선택한다. 실제 claimed_lecture_ids, branch HEAD, lease_token, epoch, source_basis, source_commit을 일치시킨다. B/D는 SVG/WebP 쌍이 포함된 draft.json, C는 원본 bundle.json 및 그 SHA에 연결된 raster-recovery-request.json 형식을 지원한다. 오래된 이종 스키마는 자기 결과 디렉터리에 새 검수 체크포인트로 정규화한다. 기존 불변 파일을 수정하지 않는다.
- 각 작업자는 자신의 control.json에 `raster_dispatch_request`로 아래 요청 구조를 남겨 A에게 인계한다. control commit 후 실제 HEAD가 바뀌므로 branch_head는 A가 최신 control commit의 실제 HEAD에서 채운다. 요청의 토큰·범위·체크포인트는 원격 control에 있는 값만 사용한다. 활성 임대 없이 A가 B/C/D 임대를 대신 취득하거나 제작하지 않는다.
- A는 현재 유효한 자기 통합 임대와 각 worker의 유효 임대를 재검증하고, 기존 main의 `production-evidence/exam80-generation-2/draft-batches/render-request-20261127.json`의 `parallel_transport` 항목에 요청 한 건을 원자 반영한다. 기존 workflow는 한 번에 한 runner로 동작하므로 진행 중인 요청을 덮어쓰지 않는다. 예약 실행 시간이 겹치지 않으면 해당 요청은 다음 실제 활성 임대에서 다시 인계한다.
- runner는 고정 소유권, 원고 경로/blob, 최신 main의 기존 target blob, 요청의 branch HEAD와 lease_token, 로컬 시각검수 근거 및 원격 SVG 해시를 대조한 뒤 새 결과 디렉터리에만 무손실 WebP 및 raster-receipt.json을 저장한다. 기존 request_id를 재사용하지 않는다. 요청을 수행 중에는 owner branch의 HEAD를 변경하지 않고, 만료나 충돌이 발생하면 실패를 기록한 뒤 새 요청으로 재시도한다. force push는 사용하지 않는다.
- owner는 실제 원격 SVG/WebP 및 해시와 시각검수를 다시 확인한 후에만 자기 임대 안에서 새 bundle을 봉인한다. 원격 렌더 성공과 전체 원고 완결성은 별개다. A가 정확한 봉인 결과를 검수하여 main 반영을 확인하기 전에는 정식 완료가 아니다.

요청 키: schema_version=1, request_id=고유 owner-prefix ID, worker_id, branch, branch_head(A가 최신 HEAD에서 확인), lease_token, epoch, generation=2, source_basis_sha256, source_commit, checkpoint_paths. 현재 renderer의 실제 동시 실행 상한은 1이다. 네 구간의 독립 제작은 그대로 유지한다.

기존 렌더링 워크플로와 승인 범위를 재사용한다. 별도 서비스 승인 요구가 실제로 나타나기 전까지 중복 승인 요청을 하지 않는다.

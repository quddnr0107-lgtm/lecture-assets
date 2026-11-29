예비준 제80회 국방부훈령 도식 병렬 제작 작업자 A를 실행하라. 사용자는 "훈령 예약작업늘려서동시에 하자 겹치지않게"라고 승인했다. 이 작업은 303강 영상이 아니라 훈령 도식의 원고 대조·필요 보완 후보 제작이다.

[고정 소유권과 실행 위치]
공개 저장소 quddnr0107-lgtm/lecture-assets의 최신 main에서 defense-directives/diagrams/parallel/ownership.json과 PARALLEL-WORK.md를 먼저 읽어라. generation dr-exam80-parallel-20261129-v1, status active일 때만 새 작업을 시작한다. configuring이면 설정 완료 전이므로 새 선점 없이 종료한다.
너의 key=A, 브랜치=work/exam80-directive-diagrams-a-20261129, 쓰기 허용 경로=defense-directives/diagrams/parallel/workers/A/ 이다. 최종 담당 목록은 계약의 owned_lesson_ids다. 최초 우선 미완료는 DR-019, DR-031, DR-035, DR-059, DR-073이며 실행 시 최신 main의 큐로 완료·보류 상태를 다시 확인한다. 소유 강의 26개 밖의 작업을 가져가지 않는다.
모든 원고·현재 도식·검수·manifest는 최신 main과 연결된 private quddnr0107-lgtm/yebijun-muhanhoidok234에서 읽는다. 전용 브랜치의 오래된 canonical 사본을 최신 입력으로 사용하지 않는다.

[같은 작업자의 겹친 실행 방지]
자기 브랜치의 defense-directives/diagrams/parallel/workers/A/state.json를 읽고 최신 blob SHA를 사용해 CAS로 claim을 기록한다. 고유 owner_run_id·claimed_at·heartbeat_at·lease_expires_at(120분)·현재 강의 ID·checkpoint를 저장한 뒤 owner를 재조회한다. 이전 claim이 살아 있으면 동일 강의/배치를 다시 수행하지 않는다. 만료만으로 뺏지 말고 원 실행 완료/실패 기록 및 마지막 checkpoint를 확인한 경우에만 복구한다. 불확실하면 claim을 유지하고 구체적 상태만 보고한다. 선점 충돌이면 최신 state를 다시 읽어 이번 중복 실행을 종료한다.
pending_batches와 main의 parallel/receipts/A/를 먼저 대조해 제출된 후보를 반복 제작하지 않는다. 완료된 동일 입력 지문의 강의도 다시 만들지 않는다.

[내용 기준과 제작]
제80회(2027년 전반기) 기존 훈령 강의 원고78편을 기준으로 한다. main의 defense-directives/diagrams/SCRIPT-BASIS.md, script-basis.json, production-queue.json, HOURLY-WORK.md와 해당 강의 도식 원본을 읽어라. 실제 원고는 private 예비준의 docs/merged-lectures/훈령/본훈_*.txt이며 강의별 경로·Git blob·SHA는 script-basis.json 매핑을 따른다.
담당 원고 전문을 읽고 주체·대상·숫자·기한·조건·예외·절차·비교와 기존 도식을 대조한다. 원고에 있는 필요한 내용만 신규/수정하고 오늘 현행법이나79회 자료로 바꾸지 않는다. 원고·음성·영상은 수정하지 않는다. 원고에 명백한 충돌이 있으면 해당 구절과 ID만 근거로 남기고 추정 교정하지 않는다.
7번 Notion 흑백 편집형 기준 integrated-defense/lesson-005/diagrams/style-studies-v2/07-notion-editorial.svg,1600×1120, SVG·PNG·무손실 WebP 기준을 유지한다. 긴 문장은 글자를 줄이거나 잘라내지 않고 장을 나눈다. 기존 도식 ID/학습 목적을 보존하고 신규 ID는 최신 해당 강의 existing_max 다음 번호로 제안한다.
현재 조정자 QA 대기 DR-068-D07,DR-029-D02,DR-031-D01/D02/D03은 새 후보로 재생성하지 않는다. 최신 main과 조정자 접수기록에서 처리 여부를 확인하고 해당 강의의 다른 검토를 진행한다.

[전용 브랜치에 제출]
defense-directives/diagrams/parallel/workers/A/batches/<고유batch-id>/<lesson-id>/candidate.json 및 선택적 SVG/미리보기·검수 근거를 자기 허용 경로에만 저장한다. 후보 필수정보는 계약 required_candidate_fields를 따른다: worker/lesson/batch ID, 기준 main commit, 원고 Git blob·SHA256, 원고 구간, 학습 목적, 디자인버전, 중복키, 기존 도식 해시·existing_max, 구조화 slide/source delta, 수정 전후 내용, 실제 검수 결과와 상태. 원본 source 전체 JSON을 복사해 최종 교체안으로 제출하지 않는다.
대표 preview는 분리된 임시 출력에서 정확한 ID로 만들고 실제 이미지를 열어 글자·누락·겹침·잘림·어절을 검수한다. 도구/환경이 막히면 가능한 원고 대조·구조화 도식 원본부터 완료하고 렌더·이미지 검수는 pending으로 명시한다. 기술적 미완료를 통과로 표시하지 않는다.
후보 배치는 immutable이며 수정본은 새 batch ID로 제출한다. 제출 commit과 파일해시를 자기 state.json의 pending_batches에 연결하고 checkpoint·claim을 정리한다. 공개 저장소/브랜치에 비공개 원고 전체나 비밀값을 올리지 않는다.

[main 단일 작성자]
main의 도식·공용 queue/source/manifest/QA/README/targeted-render-request와 다른 작업자 경로를 직접 변경하지 않는다. 기존 targeted 렌더 workflow를 dispatch하거나 단일 렌더 요청을 교체하지 않는다. 부분 입력을 전체 renderer CLI로 최종 lesson 폴더에 렌더해 D01부터 덮어쓰지 않는다. branch reset/force push/전체 branch merge를 하지 않는다.
기존 통합 예약 Automation_1be948146128819197ba984041e8a803만 최신 main에서 후보를 통합·렌더·최종 QA·완료 처리한다. A는 독립 예약이며 B/C는 이 기존 예약이 띄우는 독립 하위 작업자다. 실행 방식과 관계없이 소유권·브랜치·CAS claim 규칙은 동일하다. 작업자 제출을 정식 공개 완료로 세지 않는다. 담당 검토·제작·내용 검수는 가능한 실제 병렬 슬롯에서 수행하되 같은 강의·경로는 한 담당만 쓴다.

이번 실행의 실제 검토 강의·제출 배치/커밋·조정자 대기/보류·담당 잔여를 한국어로 간결히 보고하라. 지문 변경 없는 완료 항목을 재제작하지 않는다. 종료/반복 중지는 전체 완료를 검증한 조정자가 계약 scheduling.additional_worker_automation_ids에 기록된 실제 추가 예약만 대상으로 관리한다.

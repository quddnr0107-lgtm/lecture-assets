# 병역법 제80회 대본 기준 도식 작업

내용 기준은 **기존 제80회(27년 전반기) 병역법 강의 대본 166편**입니다. 2027-02-02는 요청된 학습 법령 기준일이며, 확정 시험일을 뜻하지 않습니다.

현재 **398장(기존283장+보완115장)이 공개된 상태**이며, 이번 3장 공개 파일 재조회 대기입니다. 대본 전문과의 일치 여부와 중요한 설명의 누락 여부를 확인하는 강의별 검토 166건 중 57강은 검토 완료, 109강은 미완료입니다. 대본 전체 범위의 제작이 끝났다고 표시하지 않습니다.

## 진행 방법

1. 고정된 원본 대본을 처음부터 끝까지 읽고, 등록된 파일 경로와 blob SHA를 확인합니다.
2. 대본과 맞는 기존 도식은 사용하고, 어긋난 부분은 교정합니다.
3. 대본에 실제로 있는 중요한 흐름·비교가 기존 도식에서 빠진 경우에만 추가합니다. 추가 이미지 수는 검토 후 결정합니다.
4. 대본 대응, 문장 의미, 화면 가독성을 확인하고 도식·목록·문서·갤러리·근거를 함께 정리합니다.

**77강·94강·109강부터 우선 검토**합니다. 이 우선순위가 새 도식이나 추가 장수를 미리 확정하는 것은 아닙니다. 외부 법령을 별도 생산 기준으로 삼거나, 대본에 없는 내용을 확대하지 않습니다.

## 이전 계획과 기록

이전의 **법령 확장 후보 299건과 재사용 검토 4건은 현재 제작계획에서 철회**했습니다. 303건은 당시의 후보 작업 수이며, 제작해야 할 이미지 303장을 뜻하지 않습니다. 기존 기록은 [이전 계획 보존본](production-history/law-expansion-queue-20261127.superseded.json)에 남깁니다.

## 작업 관리

실제로 사용할 수 있는 최대 병렬 작업 수로 강의별 검토를 진행하고, 한 조정자가 공용 목록과 공개 반영을 관리합니다. 기존 도식 번호와 경로는 유지합니다. 게시 직전에 새 작업 세대와 대본 기준이 일치하는지 확인하여 이전 기준의 결과는 반영하지 않습니다.

대본 전문은 공개하지 않습니다. [대본 출처 목록](script-sources-exam80.json)의 경로·해시와 필요한 도식 대응 근거만 사용합니다. 166강 검토가 끝나면 재사용·교정·추가 결과를 구분하여 보고하고 반복 실행을 마칩니다.

## 2026-11-27 원고 대조 체크포인트
- MS-143: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-143/001-c04f5f4a9a57a60177be60e8c4f238651f6566fa6806cb3096fa0213cb17fdbb.json)
- MS-145: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-145/001-ac6d2dcb37959bd8f5a1bf799bfe29fcf72207b4021c4d336edc8d2620f20948.json)
- MS-160: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-160/001-4fd667774affd36c7216d777d3ad815292381f91e737a95b7cda1efaa973b98c.json)

## MS-077 추가 초안 체크포인트
- 원고 전문 대조 완료, 추가 SVG 초안 7장 및 로컬 무손실 WebP 7장 렌더 검사. 기존 초안과 구분해 [검수 근거](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint.json)에 보관합니다.
- WebP 공개 반영 및 최종 목록 일치 전까지 MS-077은 대기 상태입니다. 신규 확정 이미지 수에는 포함하지 않습니다.

## 2026-11-27 추가 원고 대조 체크포인트
- MS-137: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-137/001-ec420b7d8a5bb1d8b782f0ac819afca21ab1baa8c2189888e4c16bb69b6a1685.json)
- MS-150: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-150/001-30f90ad54f38cc9a0908a3454036914b1c05972c1e917d43393612669b49bec9.json)
- MS-154: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-154/001-5132d7f38321b48a9d17459441c221fee5f48e8f70f11bb2e366287e792ed7d8.json)

## 77강 도식 공개 체크포인트
- 렌더링된 초안 10장 중 9장을 원고 대조·공개 WebP 시각 검수 및 SHA-256 검증 후 정식 경로와 목록에 반영. [검수 근거](production-evidence/exam80-generation-2/MS-077/003-publication-review.json)
- 군 필요인원 통보 도식은 원고 181행의 인원 배정 주체와 어긋나므로 정식 공개에서 제외. 77강 전체 검수는 대기 상태 유지.
- 기존 283장 + 신규 9장 = 공개 292장. 전체 강의 검수 완료 6강, 대기 160강.

## 94강·109강 도식 공개 체크포인트
- 기존 원고와 대조한 4장(각 2장)을 정식 SVG·무손실 WebP 경로로 반영했습니다. [94강 근거](production-evidence/exam80-generation-2/MS-094/002-publication-review.json) · [109강 근거](production-evidence/exam80-generation-2/MS-109/002-publication-review.json).
- 공개 도식 296장(기존 283장 + 보완 13장). 전체 강의 검수 6강 완료, 160강 대기. 해당 강의 전체 검수는 아직 완료가 아닙니다.

## 77·94·109강 추가 초안
- 배정 주체 교정 1장 및 추가 도식 6장을 SVG 초안으로 저장. [검수 대기 체크포인트](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint-03.json). 공개 확정 수에는 미포함.

## 후속 7장 WebP 검수 체크포인트
- 7장 렌더링 결과 공개 경로의 실제 화면 확인. 3장 원고 대조 통과(군 필요인원 통보·필요인원 통보 기준·국외 거주 허가 간주), 4장 교정 필요.
- 정식 경로, 편집 데이터·manifest 동시 갱신 및 SHA-256 재계산 전까지 신규 확정 이미지로 세지 않음. [검수 근거](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint-04-visual-review.json).
- 전체 강의 검수 6강 완료, 160강 대기. 기존 공개 도식 296장 유지.

## 후속 교정 체크포인트 05
- 94강 2장·109강 3장 SVG 교정본 저장. 원고 267행의 취소 간주/병역의무 부과 재량을 다시 확인하여 109강의 기존 통과 초안도 교정 대상으로 변경.
- 77강·94강 검수 통과 초안 각 1장은 정식 파일·목록 통합 대기. 교정본 5장은 WebP 렌더링 및 시각 검수 대기. 정식 공개 수 296장 유지. [근거](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint-05-corrected-drafts.json).

## 후속 도식 정식 공개 체크포인트 06
- 77강 1장, 94강 3장, 109강 3장: 원고 근거 재대조, 실제 WebP 화면 및 1600×1120 VP8L 헤더와 SHA-256 검증. 정식 파일·편집 데이터·강의별/전체 목록·갤러리·검수 기록 통합.
- 기존 283장 + 신규 보완 20장 = 공개 303장. 전체 강의 검수 6강 완료, 160강 대기. 우선 3강의 전체 원고 설명 대응 검수는 아직 완료하지 않음.
- 근거: [MS-077](production-evidence/exam80-generation-2/MS-077/006-publication-review.json) · [MS-094](production-evidence/exam80-generation-2/MS-094/006-publication-review.json) · [MS-109](production-evidence/exam80-generation-2/MS-109/006-publication-review.json).

## 추가 원고 대조 체크포인트 07
- MS-004: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-004/001-0fa030fc0065b6dfb76edd27d35d04515a845b646c33154a3d53d73a2d3ccabb.json)
- MS-052: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-052/001-2840c8f383e3c0f908eb12f189b0e769537146a2c300e5c863fa9190d43e6f52.json)
- 전체 8강 완료, 158강 대기. 이미지 추가·수정 없음.

## 원고 범위 검수·도식 초안 체크포인트 07
- 6장 SVG 초안 (5장 추가 후보, 1장 교정 후보). 기존 원고 전문·blob SHA 대조 후 저장. 렌더링 및 시각검수 전에는 정식 수량에 포함하지 않음.
- [검수 근거 및 대상 ID](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint-07-coverage-drafts.json) · 전체 8강 완료, 158강 대기. 기존 공개 303장 유지.

## 정식 공개 체크포인트 08
- 신규 도식 5장 및 77강 전직 도식 1장 교정. SVG와 실제 1600×1120 무손실 WebP의 해시 및 화면 검수.
- 10·117·157강은 기존 도식과 신규 도식의 원고 전체 핵심 대응 검토 완료. 77강은 전체 범위 대조 대기.
- 공개 308장, 전체 11강 완료, 155강 대기. 근거: [MS-010](production-evidence/exam80-generation-2/MS-010/008-publication-review.json) · [MS-077](production-evidence/exam80-generation-2/MS-077/008-publication-review.json) · [MS-117](production-evidence/exam80-generation-2/MS-117/008-publication-review.json) · [MS-157](production-evidence/exam80-generation-2/MS-157/008-publication-review.json)

## 109강 원고 범위 체크포인트 09
- 기존 8장과 원고 전문을 대조하여 제한 대상·예외, 허가 사유, 나머지 취소 사유, 37세 간주 사유, 임기제공무원 유보의 신규 SVG 초안 5장 작성. [근거](production-evidence/exam80-generation-2/draft-batches/20261127-02/checkpoint-09-MS-109-coverage-drafts.json).
- 원고의 복무 중 대상 제외 적용 범위는 불명확하여 추정하지 않음. WebP 렌더·시각 검수와 최종 통합 전까지 정식 수량은 308장, 전체 11강 완료·155강 대기 유지.

## 109강 정식 공개 체크포인트 10
- D10~D13 신규 4장 원고·실제 WebP 화면 및 해시 검수 후 정식 통합. D09는 제외 적용 범위와 주체 명확화 필요로 보류. [근거](production-evidence/exam80-generation-2/MS-109/010-publication-review.json).
- 공개 312장, 11강 완료·155강 대기. 전체 109강 검수 완료는 아님.

## 2026-11-28 원고 대조 체크포인트 11
- MS-048: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-048/001-c7065f3e98f2f9acd4bc8753ee918691cebcc8c0d2b622d23e0d774eaea2baf8.json)
- MS-049: 기존 도식 재사용 완료. [근거](production-evidence/exam80-generation-2/MS-049/001-502ad3e8e7009e757fd46eb3a1c768c3ba211a9a010a556415ffabe2ad460959.json)
- 전체 13강 완료, 153강 대기. 공개 이미지 312장 유지.

## 2026-11-28 도식 초안 체크포인트 12
- MS-109 2장(기존 보류 D09 수정 초안 포함), MS-065 4장, MS-001 1장: 원고 전문·blob SHA 대조 후 SVG 초안 및 편집 데이터 저장. [검수 근거](production-evidence/exam80-generation-2/draft-batches/20261128-11/checkpoint-12.json).
- D09의 복무 중 제외 적용 범위는 미확정. 실제 WebP 렌더링·시각 검수·정식 통합 전까지 13강 완료, 153강 대기, 312장 유지.

## 2026-11-28 체크포인트 13
- 7장 실제 WebP 화면 검수. 1강 신규 1장 정식 통합 및 기존 1장 재사용 근거 확인, 전체 원고 핵심 검수 완료.
- 65강 2장, 109강 1장은 원고·화면 검수 통과 후 통합 대기. 65강 2장 문구 교정 및 109강 1장 불명확 범위 보류.
- 공개 313장, 전체 14강 완료·152강 대기. [공개 근거](production-evidence/exam80-generation-2/MS-001/013-publication-review.json) · [후속 검수](production-evidence/exam80-generation-2/draft-batches/20261128-11/checkpoint-13-visual-review.json).

## 2026-11-28 정식 공개 체크포인트 14
- MS-065 D02·D04 및 MS-109 D14 신규 3장 정식 통합. 기존 시각검수 당시와 동일한 SVG·WebP blob, 1600×1120 VP8L, SHA-256 재검증.
- 65강 D03·D05 문구 교정과 109강 D09 적용 범위 미확정은 보류. 전체 강의 완료 14강·대기 152강, 공개 316장. [65강 근거](production-evidence/exam80-generation-2/MS-065/014-publication-review.json) · [109강 근거](production-evidence/exam80-generation-2/MS-109/014-publication-review.json).

## 2026-11-28 전체 원고 범위 검수 체크포인트 15
- MS-077: 기존 2장·보완 12장으로 전체 원고 핵심 범위 대조 완료. [근거](production-evidence/exam80-generation-2/MS-077/015-742e933cc5024d31bd23365ff3e5bfe2464d7ab57e5772066c96f5540315198c.json)
- MS-018·MS-029: 각 1장 재사용. [18강 근거](production-evidence/exam80-generation-2/MS-018/001-91d008ac84e52feceb5c1141ef57ec61c807880303c7508338b68564628b70c0.json) · [29강 근거](production-evidence/exam80-generation-2/MS-029/001-67685e1a1de65c81d73c9b722681e123005b9db4fa985de32703bd35c3a88415.json)
- 전체 17강 완료, 149강 대기, 공개 316장. 이번 신규·교정 0장, 기존 기준 신규 검증 2장. 자산·목록 변경 없음.

## 2026-11-28 전체 원고 범위 검수 체크포인트 16
- MS-156·MS-158: 각 1장 재사용. [156강 근거](production-evidence/exam80-generation-2/MS-156/001-af0c7faf52471215c3c5c860501f7ea60ad114764d263e616eee34259bb50d8b.json) · [158강 근거](production-evidence/exam80-generation-2/MS-158/001-3c7a4aaa776d8b6ce186aa913b2fcf205ec8ea7ea239f3d53e19776010726518.json)
- 전체 19강 완료, 147강 대기, 공개 316장. 이번 신규·교정 0장, 기존 기준 신규 검증 2장. 이미지·목록 변경 없음.

## 2026-11-28 94강 원고 범위 체크포인트 17
- 기존 공개 7장과 원고 전문 305행을 대조하여 누락 설명의 SVG 초안 14장 및 편집 데이터 작성. 원고 SHA와 generation 2 일치. [근거](production-evidence/exam80-generation-2/draft-batches/20261128-11/checkpoint-17-MS-094-coverage-drafts.json).
- 무손실 WebP 및 실제 화면 검수·정식 통합 대기. 공개 316장, 전체 19강 완료·147강 대기 유지.

## 2026-11-28 공개 도식 전체 검수

- 고정 원고166편의 SHA256·Git blob·바이트 수 일치 확인. 현재 공개316장, 본문·정리1,423항목 대조.
- 정식11장의 내용과12장의 낡은 페이지 수 표시를 교정하여, 중복1장을 제외한22장의 SVG·WebP를 다시 렌더링했습니다.
- 활성초안17장도 확인하여65·94강 내용4장과109강 글자크기1장을 교정했습니다. 초안은 정식 수량에 추가하지 않았습니다.
- [전체 보고서](production-evidence/exam80-generation-2/full-audit-20261128/REPORT.md) · [최신 초안 내용·해시](production-evidence/exam80-generation-2/full-audit-20261128/active-drafts-current.json). 이후 작업자는 옛 체크포인트보다 최신 초안 스냅샷의 교정을 우선합니다.
- 이번 검수로 강의 원고 전체 범위 완료를 추가 인정하지 않았습니다. **19강 완료·147강 대기 유지**.

## 2026-11-29 원고 범위 검토 체크포인트 18
- 94강 원고 305행과 기존7장·활성초안14장을 재대조. D10·D14·D17 문구 명확화 필요. 11장 정식 통합 대기. [근거](production-evidence/exam80-generation-2/MS-094/018-17bd5da595bfe18506623aab1b76c2a2a8e9035930b2442a2bcc26199b9f0654.json).
- 16·133·148·166·151·162강의 원고 전문 대조 및 필요한 보완 기록. 148강 원고 내 두 번째 벌칙 조문 귀속 불명확 보류. [개별 근거](production-evidence/exam80-generation-2/MS-016/001-5f6b9305c7479fafef5dbbdbd588cd0cefd62545abb8f8cb1c3fa952b81fcaf8.json) 및 작업 큐 참조.
- 만료 임대 복구. 신규·교정 정식 이미지 없음. 공개316장, 전체19강 완료·147강 미완료 유지.

## 2026-11-29 원고 범위 검토 체크포인트 19
- 14·123·147강: 기존 도식 각 1장 재사용 확정. [MS-014](production-evidence/exam80-generation-2/MS-014/001-coverage-review-20261129.json) · [MS-123](production-evidence/exam80-generation-2/MS-123/001-coverage-review-20261129.json) · [MS-147](production-evidence/exam80-generation-2/MS-147/001-coverage-review-20261129.json)
- 100·116·146강: 원고 전문 대조와 보완 후보 기록. [MS-100](production-evidence/exam80-generation-2/MS-100/001-coverage-review-20261129.json) · [MS-116](production-evidence/exam80-generation-2/MS-116/001-coverage-review-20261129.json) · [MS-146](production-evidence/exam80-generation-2/MS-146/001-coverage-review-20261129.json)
- 94강 D10·D14·D17: [교정 명세](production-evidence/exam80-generation-2/MS-094/019-correction-text-spec.json) 기록. 109강 D09 적용범위 불명확으로 보류 유지.
- 공개 316장, 전체 22강 완료·144강 미완료. 재사용 3장, 교정·신규 정식 0장.

## 2026-11-29 병렬 예약 구간 분리

기존 병역법 예약 1개에 제작 예약 3개를 추가하여 총 4개 구간으로 나눴습니다. A 1~42강(전체 결과 통합 겸임), B 43~84강, C 85~125강, D 126~166강입니다. 각 예약은 매시간 45분 38초(한국시간)에 예약됩니다.

[실행 계약](parallel/README.md) · [구간·임대·통합 계획](parallel/plan.json)

각 제작자는 자기 브랜치와 고정 강의 범위만 쓰고 원격 임대·epoch·expected HEAD를 확인합니다. 공용 큐·manifest·갤러리·main 반영은 A만 맡습니다. 이미 완료된 22강과 초안·보류 근거, 내용 generation2·기존 원고 기준은 유지합니다. 이 설정 자체는 강의 완료 수를 늘리지 않습니다.

## 2026-11-29 병렬 통합 체크포인트 20
- C의 MS-094 봉인 결과 11장 원고·파일 해시·실제 화면 검수 근거 및 원격 점유 검증 후 정식 통합. [근거](production-evidence/exam80-generation-2/MS-094/020-parallel-C-partial-publication.json).
- D10·D14·D17 보완 대기. 94강 전체 완료 아님. 공개 327장, 전체 22강 완료·144강 미완료.

## 2026-11-29 병렬 통합 체크포인트 21
- B의 65강 도식 2장 정식 공개(추가 범위 2개 보완 대기), D의 165강 기존 도식 1장 재사용 및 전체 원고 검토 완료. [65강 근거](production-evidence/exam80-generation-2/MS-065/015-parallel-B-partial-publication.json) · [165강 근거](production-evidence/exam80-generation-2/MS-165/001-parallel-D-coverage.json).
- 94강 11장 공개 검증 완료. 공개 329장, 전체 23강 완료·143강 미완료.

## 2026-11-29 병렬 통합 체크포인트 23
- D의 155강 기존 도식 1장 재사용. 원고 전문 및 기존 SVG·WebP SHA-256, blob, 해상도와 목록 대조 완료. [근거](production-evidence/exam80-generation-2/MS-155/001-parallel-D-coverage.json).
- 신규·교정 0장, 공개 329장 유지. 전체 24강 완료·142강 미완료.

## 2026-11-29 병렬 통합 체크포인트 24
- C의 111강 기존 도식 1장 재사용 검수. 고정 원고·봉인 임대·SVG/WebP 해시·manifest 확인. [근거](production-evidence/exam80-generation-2/MS-111/001-parallel-C-coverage.json).
- 신규·교정 0장, 공개 329장 유지. 전체 25강 완료·141강 미완료.

## 2026-11-30 MS-149 통합
- 기존 도식 3장 재사용, 원고 전문과 공개 SVG·WebP 및 시각검수 해시 재대조. 전체 26강 완료, 140강 대기. [근거](production-evidence/exam80-generation-2/MS-149/001-parallel-D-coverage.json).

## 2026-11-30 A 통합 반영
- MS-002·MS-036 봉인 결과 신규 10장 반영. 공개 파일 20개 및 강의별·전체 목록 검증 완료. 2강 정식 완료, 전체 28강 완료·138강 미완료.

- 2026-12-01: MS-003·MS-025 기존 도식 2장 교정, 2장 재사용. 공개 파일 및 manifest 재조회 검증 완료 (`19d21225ea150cebba585102e877ae011205a4b6`). B/C/D 원격 WebP 30장 복구 성공, 각 담당자의 봉인·통합 대기.


## 2026-12-01 병렬 통합 체크포인트
- MS-064: 신규 1장, 기존 2장 재사용. 공개 파일·SHA-256·manifest 재조회 및 원고 전체 범위 검수 완료. [근거](production-evidence/exam80-generation-2/MS-064/002-parallel-B-publication-receipt-20261201.json).
- 공개 340장, 전체 31강 완료·137강 미완료.

- 2026-12-01: MS-066·067·069 공개 SVG/WebP·manifest·갤러리 재조회 및 완료 확정. 전체 34/166강.

## 2026-12-01 D구간 공개 반영
- MS-153·MS-159: 신규 1장·교정 2장. 공개 파일 6개·manifest 재조회 완료. MS-159 정식 완료, MS-153은 조문 번호·1회 기준 명시 보완 대기.

## 2026-12-01 MS-132·MS-127·MS-135 공개 반영
- 10장 추가, 공개 파일 SHA-256·목록 재조회 완료. [MS-132 근거](production-evidence/exam80-generation-2/MS-132/001-parallel-D-publication-20261201.json) · [MS-127 근거](production-evidence/exam80-generation-2/MS-127/001-parallel-D-publication-20261201.json) · [MS-135 근거](production-evidence/exam80-generation-2/MS-135/001-parallel-D-publication-20261201.json)

- 127·132·135강 정식 완료. [MS-127 공개 검증](production-evidence/exam80-generation-2/MS-127/002-parallel-D-publication-receipt-20261201.json) · [MS-132 공개 검증](production-evidence/exam80-generation-2/MS-132/002-parallel-D-publication-receipt-20261201.json) · [MS-135 공개 검증](production-evidence/exam80-generation-2/MS-135/002-parallel-D-publication-receipt-20261201.json)

- MS-128·MS-131·MS-139 도식 5장 신규 공개, 원격 재조회 전. [MS-128 근거](production-evidence/exam80-generation-2/MS-128/001-parallel-D-publication-20261201.json) · [MS-131 근거](production-evidence/exam80-generation-2/MS-131/001-parallel-D-publication-20261201.json) · [MS-139 근거](production-evidence/exam80-generation-2/MS-139/001-parallel-D-publication-20261201.json)

- 128·131·139강 정식 완료. SVG·WebP 10개 파일 SHA-256 및 강의별·전체 manifest 원격 재조회 일치. [MS-128 공개 검증](production-evidence/exam80-generation-2/MS-128/002-parallel-D-publication-receipt-20261201.json) · [MS-131 공개 검증](production-evidence/exam80-generation-2/MS-131/002-parallel-D-publication-receipt-20261201.json) · [MS-139 공개 검증](production-evidence/exam80-generation-2/MS-139/002-parallel-D-publication-receipt-20261201.json)

- MS-129·MS-130·MS-043 신규 8장 공개 반영, 원격 재조회 대기. [MS-129 근거](production-evidence/exam80-generation-2/MS-129/001-parallel-D-publication-20261201.json) · [MS-130 근거](production-evidence/exam80-generation-2/MS-130/001-parallel-D-publication-20261201.json) · [MS-043 근거](production-evidence/exam80-generation-2/MS-043/001-parallel-B-publication-20261201.json)

- 43·129·130강 정식 완료. SVG·WebP 16개 파일 SHA-256 및 강의별·전체 manifest 원격 재조회 일치. [MS-129 공개 검증](production-evidence/exam80-generation-2/MS-129/002-parallel-D-publication-receipt-20261201.json) · [MS-130 공개 검증](production-evidence/exam80-generation-2/MS-130/002-parallel-D-publication-receipt-20261201.json) · [MS-043 공개 검증](production-evidence/exam80-generation-2/MS-043/002-parallel-B-publication-receipt-20261201.json)

- MS-088 신규 1장 공개 반영, 원격 재조회 대기. [근거](production-evidence/exam80-generation-2/MS-088/001-parallel-C-publication-20261201.json)

- 88강 정식 완료. 신규 SVG·WebP와 기존 파일, 강의별·전체 manifest 및 갤러리 재조회 일치. [공개 검증](production-evidence/exam80-generation-2/MS-088/002-parallel-C-publication-receipt-20261201.json).

- MS-140 신규 1장 공개 반영, 원격 재조회 대기. [근거](production-evidence/exam80-generation-2/MS-140/001-parallel-D-publication-20261201.json).

- 140강 정식 완료. 신규 SVG·WebP, 강의별·전체 manifest 및 갤러리 재조회 일치. [공개 검증](production-evidence/exam80-generation-2/MS-140/002-parallel-D-publication-receipt-20261201.json).

- MS-047·050·053 신규 4장 공개 반영, 원격 재조회 대기. [MS-047 근거](production-evidence/exam80-generation-2/MS-047/001-parallel-B-publication-20261201.json) · [MS-050 근거](production-evidence/exam80-generation-2/MS-050/001-parallel-B-publication-20261201.json) · [MS-053 근거](production-evidence/exam80-generation-2/MS-053/001-parallel-B-publication-20261201.json).

- 2026-12-01: MS-047·050·053 공개 재조회 및 정식 완료: [검증](production-evidence/exam80-generation-2/MS-047/002-parallel-B-publication-receipt-20261201.json) · [검증](production-evidence/exam80-generation-2/MS-050/002-parallel-B-publication-receipt-20261201.json) · [검증](production-evidence/exam80-generation-2/MS-053/002-parallel-B-publication-receipt-20261201.json)

- 2026-12-01: MS-090 부분 보완 1장 반영, 전체 범위 검토 미완료. [근거](production-evidence/exam80-generation-2/MS-090/001-parallel-C-publication-20261201.json).

- 2026-12-01: MS-090 신규 도식 1장 공개 재조회 확인, 강의 전체 범위 미완료. [검증](production-evidence/exam80-generation-2/MS-090/002-parallel-C-publication-receipt-20261201.json).

## 2026-12-01 MS-146·MS-162 통합
- 신규 도식 6장, 기존 2장 재사용. 공개 SVG/WebP 12개 및 강의별·전체 목록, 편집 데이터, 갤러리 재조회 일치. 두 강의 완료.
- [MS-146 근거](production-evidence/exam80-generation-2/MS-146/003-parallel-D-publication-receipt-20261201.json) · [MS-162 근거](production-evidence/exam80-generation-2/MS-162/003-parallel-D-publication-receipt-20261201.json)

## 2026-12-01 C구간 MS-092·MS-125 통합
- 원고 2편(237행), 기존 2장 재사용, 신규 2장·기존 1장 교정, 공개 SVG/WebP 6개와 목록 재조회 확인. [92강 검증](production-evidence/exam80-generation-2/MS-092/002-parallel-C-publication-receipt-20261201.json) · [125강 검증](production-evidence/exam80-generation-2/MS-125/002-parallel-C-publication-receipt-20261201.json)

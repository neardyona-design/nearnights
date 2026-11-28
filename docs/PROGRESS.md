# NN-B-001 — NearNights Stock Image Studio checkpoint

- Recorded: 2026-11-29 KST
- Branch: feature/stock-image-studio
- Candidate code SHA: `b18d0724da92cf5fdfd3e7ef15fac28a3b15b097`
- Current candidate version: 0.1.0-dev; proposed first release: v0.1.0 (subject to gates)
- Source change: [commit](https://github.com/sebia1993/nearnights/commit/b18d0724da92cf5fdfd3e7ef15fac28a3b15b097); [CI](https://github.com/sebia1993/nearnights/actions/runs/46160890364) completed successfully (all five jobs passed).
- Prior SHA 851eeeb: three-platform compileall and unittest success ([run](https://github.com/sebia1993/nearnights/actions/runs/46160586291)); not proof for current candidate.
- Files changed: studio/core.py, studio/gui.py, studio/__main__.py, tests/test_studio.py, .github/workflows/studio-checks.yml, docs/STOCK_IMAGE_STUDIO.md.
- Current code added Windows single-EXE build, real Linux and packaged Windows CPU smoke, GUI smoke, candidate SHA/checksum, output dimensions/IEND checks and live logs.
- Release: v0.1.0 draft created; not publicly published. Mail: not sent. No verified public asset URL.
- PR: none. main and upstream unchanged.

## Progress methodology (initial baseline)
Implementation = sum of points implemented / 100. Source implementation is not runtime verification. Partial point criteria for stage 4: 5 points each for presets/camera variation, live log, additional design parameters and high-resolution thumbnails, and retry. Other stages are binary on listed source implementation criteria. Verification uses the same weights only once each gate is proven on exact candidate SHA (or evidence for unchanged code linked and explicitly justified). Latest tested source SHA CI passed 5/5. Overall verification remains incomplete: actual cancellation, final design features and independent EXE digest readback remain pending. Prior SHA is not counted. No previous comparable estimate.

| Work package | Weight | Implemented points | Implementation criterion | Verification criterion |
|---|---:|---:|---|---|
| GUI·환경 설정 | 20 | 20 | 독립 UI, Blender/출력/해상도/장치 설정 및 유효성 검사 | EXE GUI 및 설정 테스트 |
| 렌더 엔진 연동 | 20 | 20 | 원본 장면 재사용, CLI 호출, CPU/GPU 선택·파일 생성 | 실제 Blender Linux/Windows CPU 렌더 및 결과 검사 |
| 배치 실행·결과 관리 | 20 | 20 | 1~100장, 취소, 큐, manifest, 로그, 충돌 방지 | 배치 단위 테스트 및 실제 취소 검증 |
| 디자인·UX 고도화 | 20 | 10 | 5점씩: 3색/카메라 변형, 실시간 로그, 추가 프리셋·고해상도 썸네일, 실패 재시도 | 프리셋·재시도·썸네일 검증 |
| 패키징·개발자 검증 기반 | 20 | 20 | 단일 EXE 빌드 스크립트, CI smoke 및 후보 SHA/체크섬 자동 수집 | 후보 정확 SHA CI 완료 및 EXE 아티팩트 검증 |
| Total | 100 | 90 | initial estimated 90% | CI passed 5/5; overall gates incomplete |

## Next actions
1. Inspect exact candidate CI run 46160890364 after completion; inspect failed step/logs, fix code and rerun if needed. Avoid duplicate builds.
2. Complete additional design controls, high-resolution thumbnails, failed job retry, actual cancellation and regression tests. Do not remove existing checks.
3. Confirm exact final Windows executable startup and actual packaged CPU render; verify asset size/SHA-256; record source SHA and evidence.
4. Obtain upstream author redistribution authorization or applicable license before publishing publicly. This is a release gate, not permission to stop independent work.
5. Publish actual Windows EXE release asset using approved capability; verify asset URL. Send one completion email only after success. Keep personal data outside repo. If release connector cannot publish, identify supported workflow path and permissions without bypassing restrictions.

## Separate user validation
Physical GPU compatibility, user Windows/macOS environment, stock image visual quality and production acceptance: pending. Do not claim passed.

## Blockers
- Current tested source CI passed; new release-infrastructure run is queued.
- Original code redistribution permission/license unconfirmed (publication gate).
- Direct release create/upload connector not currently exposed; explore approved GitHub Actions release path after gates.
- Verified Windows candidate artifact exists; no published release or email yet.

## Status page
[status/index.html](../status/index.html) (download/open locally; GitHub blob is not a hosted dashboard).

## v0.1.0 release preparation checkpoint
- User requested release now, so prepare initial milestone from existing tested source SHA, not claim full B-plan completion. Remaining features stay explicitly incomplete.
- Release preparation commit: [eb31f79](https://github.com/sebia1993/nearnights/commit/eb31f79f28a31f516e23e14fa9deaf7762def9f4); [workflow](https://github.com/sebia1993/nearnights/actions/runs/46162253508) completed successfully; verified candidate artifact SHA, EXE header and SHA-256, then created a draft.
- Existing tested source SHA: b18d0724da92cf5fdfd3e7ef15fac28a3b15b097; [successful build](https://github.com/sebia1993/nearnights/actions/runs/46160890364), artifact 15269860610, compressed size 11366873 bytes, archive digest sha256:e794623782668a05d311baf943c9e95195ce288b977cb70f956fbbd999d7bc60 (not EXE digest).
- New workflow definition also triggered [CI](https://github.com/sebia1993/nearnights/actions/runs/46162253411); do not manually rerun or use it as evidence for the old binary.
- Public publication is still gated by upstream redistribution authorization (no license found); don't publish draft or email completion until gates satisfied. User request to release this milestone is recorded; do not equate it with third-party permission.
- Draft release ID 461671298 confirmed, not publicly published. Next: obtain redistribution authorization; publish the draft and verify the final public direct URL before sending both recipient-specific completion messages. No new source feature scope claimed completed. Keep main and upstream unchanged.

- Draft readback: [v0.1.0 draft](https://github.com/sebia1993/nearnights/releases/tag/untagged-e50e81036de17fc47b01). EXE name NearNightsStudio.exe, size 11610451 bytes, SHA-256 9cbaada68942a89acfe220e95bb5cd07909d8dad65d1cbf8f3afb68f00675a5c. CANDIDATE_SHA.txt and SHA256SUMS.txt attached. Draft only; do not send unpublished links as completed release. The original source repository still has no license; user/author authorization remains the publication gate.

## Publication authorization
- 2026-11-29 KST: repository owner confirmed original author's redistribution permission in the development conversation. Initial v0.1.0 milestone publication approved; full B-plan is still 90% implemented. No new source or original script modification.
- Publish existing draft ID 461671298 only, with exact candidate SHA and confirmed Windows EXE checksum. Verify public download before sending completion emails. No personal recipient information recorded here.

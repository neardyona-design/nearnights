# NN-B-001 — NearNights Stock Image Studio checkpoint

- Recorded: 2026-11-29 KST
- Branch: feature/stock-image-studio
- Candidate code SHA: `b18d0724da92cf5fdfd3e7ef15fac28a3b15b097`
- Current candidate version: 0.1.0-dev; proposed first release: v0.1.0 (subject to gates)
- Source change: [commit](https://github.com/sebia1993/nearnights/commit/b18d0724da92cf5fdfd3e7ef15fac28a3b15b097); [CI](https://github.com/sebia1993/nearnights/actions/runs/46160890364) currently in progress at observation.
- Prior SHA 851eeeb: three-platform compileall and unittest success ([run](https://github.com/sebia1993/nearnights/actions/runs/46160586291)); not proof for current candidate.
- Files changed: studio/core.py, studio/gui.py, studio/__main__.py, tests/test_studio.py, .github/workflows/studio-checks.yml, docs/STOCK_IMAGE_STUDIO.md.
- Current code added Windows single-EXE build, real Linux and packaged Windows CPU smoke, GUI smoke, candidate SHA/checksum, output dimensions/IEND checks and live logs.
- Release: none. Mail: not sent. No final release asset URL.
- PR: none. main and upstream unchanged.

## Progress methodology (initial baseline)
Implementation = sum of points implemented / 100. Source implementation is not runtime verification. Partial point criteria for stage 4: 5 points each for presets/camera variation, live log, additional design parameters and high-resolution thumbnails, and retry. Other stages are binary on listed source implementation criteria. Verification uses the same weights only once each gate is proven on exact candidate SHA (or evidence for unchanged code linked and explicitly justified). Latest candidate verification currently unknown because CI is in progress; prior SHA is not counted. No previous comparable estimate.

| Work package | Weight | Implemented points | Implementation criterion | Verification criterion |
|---|---:|---:|---|---|
| GUI·환경 설정 | 20 | 20 | 독립 UI, Blender/출력/해상도/장치 설정 및 유효성 검사 | EXE GUI 및 설정 테스트 |
| 렌더 엔진 연동 | 20 | 20 | 원본 장면 재사용, CLI 호출, CPU/GPU 선택·파일 생성 | 실제 Blender Linux/Windows CPU 렌더 및 결과 검사 |
| 배치 실행·결과 관리 | 20 | 20 | 1~100장, 취소, 큐, manifest, 로그, 충돌 방지 | 배치 단위 테스트 및 실제 취소 검증 |
| 디자인·UX 고도화 | 20 | 10 | 5점씩: 3색/카메라 변형, 실시간 로그, 추가 프리셋·고해상도 썸네일, 실패 재시도 | 프리셋·재시도·썸네일 검증 |
| 패키징·개발자 검증 기반 | 20 | 20 | 단일 EXE 빌드 스크립트, CI smoke 및 후보 SHA/체크섬 자동 수집 | 후보 정확 SHA CI 완료 및 EXE 아티팩트 검증 |
| Total | 100 | 90 | initial estimated 90% | current candidate unconfirmed |

## Next actions
1. Inspect exact candidate CI run 46160890364 after completion; inspect failed step/logs, fix code and rerun if needed. Avoid duplicate builds.
2. Complete additional design controls, high-resolution thumbnails, failed job retry, actual cancellation and regression tests. Do not remove existing checks.
3. Confirm exact final Windows executable startup and actual packaged CPU render; verify asset size/SHA-256; record source SHA and evidence.
4. Obtain upstream author redistribution authorization or applicable license before publishing publicly. This is a release gate, not permission to stop independent work.
5. Publish actual Windows EXE release asset using approved capability; verify asset URL. Send one completion email only after success. Keep personal data outside repo. If release connector cannot publish, identify supported workflow path and permissions without bypassing restrictions.

## Separate user validation
Physical GPU compatibility, user Windows/macOS environment, stock image visual quality and production acceptance: pending. Do not claim passed.

## Blockers
- Latest CI in progress (temporary).
- Original code redistribution permission/license unconfirmed (publication gate).
- Direct release create/upload connector not currently exposed; explore approved GitHub Actions release path after gates.
- No actual EXE or email yet.

## Status page
[status/index.html](../status/index.html) (download/open locally; GitHub blob is not a hosted dashboard).

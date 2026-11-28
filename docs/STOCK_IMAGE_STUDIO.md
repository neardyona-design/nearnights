# NearNights Stock Image Studio — B안 / 0.1.0-dev

## 목표
Blender 설치본을 백그라운드로 호출하는 독립 데스크톱 GUI. 기존 AI Chip V3 스크립트는 변경하지 않는다. 향후 여러 스톡 이미지 생성기와 Photoshop 연동을 추가할 수 있는 구조를 마련한다.

## 실행
Python 3.10+ (Tkinter 포함) 및 Blender 4.2 이상(우선 검증 대상 5.x)을 설치한다.
저장소 루트에서 `python -m studio` 실행. Windows는 Blender 폴더의 blender.exe를 선택하고, macOS는 Blender.app/Contents/MacOS/Blender를 선택한다. Linux에서 Tkinter가 없다면 배포판의 python3-tk 패키지를 설치한다.
미리보기 25%, 32 Samples, 1장, CPU로 최초 검증을 권장한다. 이후 AUTO 및 100%, 96 Samples 등을 선택한다.
렌더링 결과는 지정한 폴더 아래 고유 배치 폴더로 분리된다. PNG, 개별 로그, JSON 작업 설정, manifest.json이 생성된다.

## 구현된 1차 범위
- GUI: Blender 자동 탐색/선택, 출력 경로, 색상 프리셋, 해상도, 샘플, 장치, 수량, Seed
- 큐: 직렬 작업, 백그라운드 실행, 취소, 결과 목록, 완료 개수, 25% 결과 미리보기
- 렌더: 원본 scene 재사용, cyan/violet/amber, Seed에 따른 카메라 변형(원본 PCB 패턴 seed는 변경하지 않음)
- GPU: AUTO 탐색, CPU fallback (GPU 초기화/렌더 실패 시 작업 실패 기록), 명시 장치는 없으면 실패
- 결과: PNG 자동 저장, 충돌 없는 배치 폴더, 로그, 상태 manifest
- 기존 main 및 upstream 유지

## 검증 명령
`python -m unittest discover -s tests -v`
`python -m compileall -q studio tests`

## 승인 기준 및 남은 작업
1. Windows/macOS 실제 UI 실행 및 Blender 5.x CPU 25% 렌더 검증.
2. 실제 GPU별 호환성/성능, 100% 출력, 취소 시 잔류 프로세스 확인.
3. 카메라/팔레트 결과 품질과 스톡 이미지 적합성 확인.
4. 배치 실패 복구, 실시간 렌더 로그/진행률, 디자인 프리셋 확장 및 썸네일.
5. Windows 단일 EXE 패키징 및 배포 검증. Blender는 별도 설치 필요.
6. 원본 라이선스/재배포 허용 범위 확인 후 공개 릴리즈.

현 상태: 소스 MVP, 실제 Blender/Windows 실행 및 렌더링 검증 전. 실행 파일이나 정식 릴리즈로 간주하지 않는다.

## 후보 빌드 검증
Windows x64 단일 EXE는 PyInstaller로 생성하며 Blender 설치본은 번들하지 않는다. CI는 Python 검사, Blender 5.0.1 Linux CPU 실제 렌더, Windows EXE GUI 기동 및 실제 EXE를 통한 CPU 렌더, PNG 크기 확인, 후보 SHA 및 SHA-256을 기록한다. CI 아티팩트는 검증 후보일 뿐 정식 Release Asset이 아니다. 실제 사용자 PC 및 물리 GPU 검증, 라이선스/재배포 허용 범위는 별도 상태로 관리한다.

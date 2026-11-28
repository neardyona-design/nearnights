# nearnights

스톡 이미지 제작 자동화 스크립트 관리 저장소.

## Blender

- [AI 데이터칩 V3](blender/ai-chip/blender_blue_neon_ai_chip_v3.py): Blender 5.x 대상 테스트 스크립트. 실제 렌더링 검증은 아직 진행되지 않았습니다.
- Blender Text Editor에서 파일을 열고 Alt+P로 실행합니다. 새 장면을 생성하며 F12로 렌더링합니다.
- 기본 해상도 25% (1500 × 1000), 최종 100% (6000 × 4000).
- 자동 저장 없음. 작업 파일은 File > Save As, 렌더 이미지는 Image > Save As로 저장합니다.

향후 Photoshop JSX, Python 및 하이브리드 디자인 스크립트를 별도 폴더로 관리할 예정입니다.

## NearNights Stock Image Studio (개발 중)

독립형 데스크톱 앱 MVP: Blender를 백그라운드로 호출해 디자인 설정, 색상 프리셋, 렌더링 및 일괄 이미지 저장을 관리합니다. Python 3.10+ 및 Blender 4.2+ 필요. 저장소 루트에서 `python -m studio` 실행.

[개발 명세 및 검증 안내](docs/STOCK_IMAGE_STUDIO.md) · 실제 Blender 렌더링/Windows 실행 미검증.

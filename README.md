# ComfyUI Anima 카메라 앵글 한국어판

한국어 사용자가 ComfyUI에서 카메라 각도를 쉽게 조절할 수 있도록 [xunying7860의 원본](https://github.com/xunying7860/Comfyui-Anima_camera_angle)을 번역한 프로젝트입니다. 3D 장면에서 카메라 위치와 각도를 조절하면 Anima, Illustrious 등의 모델에 사용할 카메라 프롬프트를 생성합니다.

## 설치

ComfyUI의 `custom_nodes` 폴더에서 실행하세요.

```sh
git clone https://github.com/netckle-246/ComfyUI-Anima-Camera-Angle-KR.git
```

ComfyUI를 재시작한 뒤 `Anima/카메라`에서 **Anima 카메라 제어**를 추가하세요. 원본을 이미 설치했다면 같은 노드 ID가 중복 등록되지 않도록 원본을 비활성화한 뒤 한국어판을 사용하세요.

## 노드 사용법

| 입력 | 설명 |
| --- | --- |
| `pos_x` | 방위각. 0은 정면, 0.5는 오른쪽 90°, ±1은 후면입니다. |
| `pos_y` | 높이. 0.2 초과는 하이 앵글, -0.2 미만은 로우 앵글, 그 사이는 아이 레벨입니다. |
| `pos_z` | 피사체와의 거리. 3D 조작에서 거리 단계를 바꿀 수 있습니다. |
| `roll` | 카메라 기울기. 더치 앵글 프롬프트에 반영됩니다. |
| `extra_config` | 선택 입력. **Anima 카메라 추가 프롬프트** 노드의 출력을 연결합니다. |

보라색 링의 분홍색 점으로 방위각, 청록색 호의 점으로 높이, 노란색 점으로 카메라 위치를 조절합니다. **시점 초기화**로 시점을 되돌리고 **태그**에서 각도와 거리별 프롬프트, XY 배율, 전체 배율, 축별 추가 가중치를 설정할 수 있습니다.

**Anima 카메라 추가 프롬프트**에서는 극단적 하이·로우 앵글과 가중치, 렌즈, 피사계 심도, 카메라 움직임, 구도, 스타일을 설정할 수 있습니다.

한국어판은 노드 이름, 메뉴, 버튼, 태그 패널과 선택값을 번역했습니다. 모델에 전달되는 기본 프롬프트는 영어이며 기존 노드 ID와 위젯 키를 사용합니다.

## 출처와 라이선스

- 원본 프로젝트 [xunying7860/Comfyui-Anima_camera_angle](https://github.com/xunying7860/Comfyui-Anima_camera_angle). 원본 README에 명시된 MIT 라이선스 전문은 [LICENSE](LICENSE)에 포함되어 있습니다.
- 동봉된 Three.js r167의 저작권 고지와 MIT 라이선스는 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)에 포함되어 있습니다.

# 일기장 데이터를 바탕으로 finetune 진행

1. bound box로 만든 데이터에 수동으로 한글 라벨링을 진행

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word && python labeling_server.py

![image.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/image.png)

1. 사전학습된 손글씨 모델을 한글 라벨링 데이터로 fine tune 진행

```
### 이미지 파일 개수

| 구분 | 이미지 파일 개수 | 비율 |
|------|----------------|------|
| **Train** | 8개 | 66.7% |
| **Valid** | 2개 | 16.7% |
| **Test** | 2개 | 16.7% |
| **총계** | **12개** | 100% |

### 바운딩 박스 개수 (크롭된 음절 이미지)

| 구분 | 바운딩 박스 개수 | 비율 |
|------|----------------|------|
| **Train** | 2,792개 | 67.1% |
| **Valid** | 724개 | 17.4% |
| **Test** | 644개 | 15.5% |
```

```markdown
# 한글 라벨링 데이터 구조 설명

## 📋 목차

1. [개요](#개요)
2. [데이터 구조](#데이터-구조)
3. [데이터 흐름도](#데이터-흐름도)
4. [파일 형식 상세 설명](#파일-형식-상세-설명)
5. [좌표 변환](#좌표-변환)
6. [데이터 처리 파이프라인](#데이터-처리-파이프라인)

---

## 개요

한글 라벨링 데이터는 **YOLO 형식의 bounding box**와 **한글 텍스트 라벨**을 결합한 구조로 구성됩니다. 전체 프로세스는 다음과 같습니다:

```
원본 이미지 → YOLO Detection → 한글 인식 → JSON 라벨 → gt.txt 생성
```

---

## 데이터 구조

### 전체 디렉토리 구조

```
Hangeul/
├── train/
│   ├── images/              # 원본 이미지 파일들
│   │   ├── image001.jpg
│   │   ├── image002.jpg
│   │   └── ...
│   └── labels/              # YOLO 형식 라벨 파일들
│       ├── image001.txt     # YOLO bounding box 좌표
│       ├── image001_labels.json  # 한글 라벨이 추가된 JSON 파일
│       ├── image002.txt
│       └── ...
└── ...

finetune_images/             # 크롭된 개별 음절 이미지들
├── image001_box0001.png
├── image001_box0002.png
└── ...

gt_finetune.txt              # 최종 학습용 gt.txt 파일
```

---

## 데이터 흐름도

### 전체 프로세스 흐름

```
┌─────────────────┐
│  원본 이미지     │
│  (문서 전체)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  YOLO Detection │
│  (문자 영역 탐지)│
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────────┐
│  YOLO 라벨 파일  │      │  바운딩 박스 좌표 │
│  (image001.txt) │      │  (정규화 좌표)    │
└────────┬────────┘      └──────────────────┘
         │
         │ 매칭
         ▼
┌─────────────────┐      ┌──────────────────┐
│  한글 인식 모델  │      │  인식 결과       │
│  (음절 인식)    │      │  (예측 텍스트)    │
└────────┬────────┘      └──────────────────┘
         │
         │ 결합
         ▼
┌─────────────────┐
│  JSON 라벨 파일  │
│  (*_labels.json)│
└────────┬────────┘
         │
         │ 크롭 및 변환
         ▼
┌─────────────────┐      ┌──────────────────┐
│  크롭된 이미지   │      │  gt.txt 파일     │
│  (개별 음절)    │      │  (학습 데이터)    │
└─────────────────┘      └──────────────────┘
```

### 데이터 변환 과정

```
┌─────────────────────────────────────────────────────────┐
│ 1단계: YOLO Detection                                    │
│                                                          │
│  원본 이미지 (1920x1080)                                 │
│  ┌────────────────────────────────────┐                 │
│  │                                    │                 │
│  │  [상] [쾌] [하] [였] [다] ...     │                 │
│  │                                    │                 │
│  └────────────────────────────────────┘                 │
│                                                          │
│  → YOLO 형식 라벨 (image001.txt)                        │
│    0 0.092 0.090 0.037 0.027  # [상]                   │
│    0 0.131 0.092 0.036 0.019  # [쾌]                   │
│    0 0.163 0.092 0.026 0.019  # [하]                   │
└─────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ 2단계: 한글 인식                                         │
│                                                          │
│  바운딩 박스 크롭 → 개별 음절 이미지                     │
│  ┌──┐  ┌──┐  ┌──┐  ┌──┐                                │
│  │상│  │쾌│  │하│  │였│                                │
│  └──┘  └──┘  └──┘  └──┘                                │
│                                                          │
│  → 인식 결과 JSON                                        │
│    {                                                     │
│      "image": "image001.jpg",                           │
│      "syllables": [                                     │
│        {"bbox": [x1,y1,x2,y2], "predicted": "상"},     │
│        {"bbox": [x1,y1,x2,y2], "predicted": "쾌"},     │
│        ...                                              │
│      ]                                                   │
│    }                                                     │
└─────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ 3단계: 라벨 매칭 및 JSON 생성                            │
│                                                          │
│  YOLO 박스 + 인식 결과 → JSON 라벨                       │
│                                                          │
│  image001_labels.json:                                   │
│  [                                                       │
│    {                                                     │
│      "box_id": 1,                                       │
│      "yolo_format": {                                   │
│        "class": 0,                                     │
│        "x_center": 0.092,                              │
│        "y_center": 0.090,                              │
│        "width": 0.037,                                 │
│        "height": 0.027                                 │
│      },                                                 │
│      "korean_label": "상",                             │
│      "confidence": 0.95,                                │
│      "iou": 0.87                                       │
│    },                                                   │
│    ...                                                  │
│  ]                                                       │
└─────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ 4단계: 크롭 및 gt.txt 생성                               │
│                                                          │
│  JSON 라벨 → 바운딩 박스 크롭 → 개별 이미지 저장        │
│                                                          │
│  크롭된 이미지:                                          │
│  - image001_box0001.png (상)                           │
│  - image001_box0002.png (쾌)                           │
│  - image001_box0003.png (하)                           │
│                                                          │
│  gt_finetune.txt:                                        │
│  /path/to/image001_box0001.png  상                      │
│  /path/to/image001_box0002.png  쾌                      │
│  /path/to/image001_box0003.png  하                      │
└─────────────────────────────────────────────────────────┘
```

---

## 파일 형식 상세 설명

### 1. YOLO 형식 라벨 파일 (`*.txt`)

**형식:**
```
class_id x_center y_center width height
```

**특징:**
- 모든 좌표는 **정규화된 값** (0.0 ~ 1.0)
- `x_center`, `y_center`: 바운딩 박스 중심점
- `width`, `height`: 바운딩 박스 크기
- 한 줄 = 하나의 바운딩 박스

**예시:**
```
0 0.09202424242424243 0.09053984575835475 0.03768484848484849 0.027026563838903162
0 0.13121212121212122 0.09246786632390745 0.03632121212121212 0.01969151670951156
0 0.16356969696969695 0.0920822622107969 0.02621212121212121 0.01969151670951156
```

**시각화:**
```
이미지 (1920x1080)
┌────────────────────────────────────┐
│                                    │
│     ┌──┐                           │
│     │상│  ← (0.092, 0.090)         │
│     └──┘                           │
│        ┌──┐                        │
│        │쾌│  ← (0.131, 0.092)      │
│        └──┘                        │
│           ┌──┐                     │
│           │하│  ← (0.163, 0.092)   │
│           └──┘                     │
│                                    │
└────────────────────────────────────┘
```

---

### 2. JSON 라벨 파일 (`*_labels.json`)

**구조:**
```json
[
  {
    "box_id": 1,
    "yolo_format": {
      "class": 0,
      "x_center": 0.09202424242424243,
      "y_center": 0.09053984575835475,
      "width": 0.03768484848484849,
      "height": 0.027026563838903162
    },
    "korean_label": "상",
    "confidence": 0.95,
    "iou": 0.87
  },
  {
    "box_id": 2,
    "yolo_format": {
      "class": 0,
      "x_center": 0.13121212121212122,
      "y_center": 0.09246786632390745,
      "width": 0.03632121212121212,
      "height": 0.01969151670951156
    },
    "korean_label": "쾌",
    "confidence": 0.92,
    "iou": 0.85
  }
]
```

**필드 설명:**

| 필드 | 타입 | 설명 |
|------|------|------|
| `box_id` | integer | 바운딩 박스 고유 ID (1부터 시작) |
| `yolo_format` | object | YOLO 형식 좌표 정보 |
| `yolo_format.class` | integer | 클래스 ID (한글 문자는 보통 0) |
| `yolo_format.x_center` | float | 중심점 X 좌표 (정규화, 0.0~1.0) |
| `yolo_format.y_center` | float | 중심점 Y 좌표 (정규화, 0.0~1.0) |
| `yolo_format.width` | float | 박스 너비 (정규화, 0.0~1.0) |
| `yolo_format.height` | float | 박스 높이 (정규화, 0.0~1.0) |
| `korean_label` | string | 한글 라벨 (음절 단위) |
| `confidence` | float | 인식 신뢰도 (0.0~1.0) |
| `iou` | float | IoU (Intersection over Union) 점수 |

---

### 3. gt.txt 파일 (최종 학습 데이터)

**형식:**
```
이미지경로\t한글라벨
```

**특징:**
- 탭(`\t`)으로 이미지 경로와 라벨 구분
- 절대 경로 또는 상대 경로 사용 가능
- 한 줄 = 하나의 학습 샘플

**예시:**
```
/Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word/gt_finetune/20251207_135836/finetune_images/1957-2-_1-2-32_png.rf.fa32d33ae94cacb276092011cd8a55ea_box0295.png	안
/Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word/gt_finetune/20251207_135836/finetune_images/1957-2-_1-2-13_png.rf.35f7a836531f8db0215f49b8b4945b6d_box0102.png	어
/Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word/gt_finetune/20251207_135836/finetune_images/1957-2-_1-2-32_png.rf.fa32d33ae94cacb276092011cd8a55ea_box0030.png	와
```

**데이터 구조:**
```
gt.txt
├── 이미지 경로 (절대 경로)
│   └── 크롭된 개별 음절 이미지
│       └── 파일명: {원본이미지명}_box{박스ID}.png
└── 한글 라벨 (단일 음절)
    └── 예: "안", "어", "와", "니", "러"
```

---

## 좌표 변환

### YOLO 형식 → 픽셀 좌표

**YOLO 형식:**
- `x_center`, `y_center`: 중심점 (정규화, 0.0~1.0)
- `width`, `height`: 크기 (정규화, 0.0~1.0)

**픽셀 좌표 변환 공식:**
```python
# 이미지 크기
img_width = 1920
img_height = 1080

# YOLO 좌표 (정규화)
x_center = 0.092  # 정규화된 중심 X
y_center = 0.090  # 정규화된 중심 Y
width = 0.037     # 정규화된 너비
height = 0.027    # 정규화된 높이

# 픽셀 좌표로 변환
x_center_px = x_center * img_width   # 0.092 * 1920 = 176.64
y_center_px = y_center * img_height  # 0.090 * 1080 = 97.2
width_px = width * img_width          # 0.037 * 1920 = 71.04
height_px = height * img_height      # 0.027 * 1080 = 29.16

# 바운딩 박스 경계 좌표
x_min = x_center_px - width_px / 2   # 176.64 - 35.52 = 141.12
y_min = y_center_px - height_px / 2 # 97.2 - 14.58 = 82.62
x_max = x_center_px + width_px / 2   # 176.64 + 35.52 = 212.16
y_max = y_center_px + height_px / 2 # 97.2 + 14.58 = 111.78
```

**시각화:**
```
YOLO 좌표 (정규화)              픽셀 좌표
┌─────────────────┐           ┌─────────────────┐
│                 │           │                 │
│   (0.092, 0.090)│           │   (176, 97)     │
│        ●        │           │        ●        │
│                 │           │                 │
│  w:0.037        │           │  w:71px         │
│  h:0.027        │           │  h:29px         │
│                 │           │                 │
└─────────────────┘           └─────────────────┘
     (0.0~1.0)                      (0~1920, 0~1080)
```

### 좌표 변환 그래프

```
┌─────────────────────────────────────────────────────────┐
│ YOLO 좌표계 (정규화)                                     │
│                                                          │
│  (0,0)                    (1,0)                         │
│    ┌────────────────────────┐                           │
│    │                        │                           │
│    │      (x_center, y_center)                          │
│    │            ●            │                           │
│    │         ┌─────┐         │                           │
│    │         │     │         │                           │
│    │         └─────┘         │                           │
│    │        width            │                           │
│    │        height           │                           │
│    │                        │                           │
│    └────────────────────────┘                           │
│  (0,1)                    (1,1)                         │
│                                                          │
│  모든 좌표: 0.0 ~ 1.0                                    │
└─────────────────────────────────────────────────────────┘
                          │
                          │ 변환 (× 이미지 크기)
                          ▼
┌─────────────────────────────────────────────────────────┐
│ 픽셀 좌표계                                              │
│                                                          │
│  (0,0)                    (W,0)                         │
│    ┌────────────────────────┐                           │
│    │                        │                           │
│    │      (x_center_px, y_center_px)                    │
│    │            ●            │                           │
│    │         ┌─────┐         │                           │
│    │         │     │         │                           │
│    │         └─────┘         │                           │
│    │        width_px         │                           │
│    │        height_px        │                           │
│    │                        │                           │
│    └────────────────────────┘                           │
│  (0,H)                    (W,H)                         │
│                                                          │
│  모든 좌표: 0 ~ W (너비), 0 ~ H (높이)                  │
└─────────────────────────────────────────────────────────┘
```

---

## 데이터 처리 파이프라인

### 단계별 처리 과정

#### 1단계: YOLO Detection 결과 저장

**입력:** 원본 이미지  
**출력:** YOLO 형식 라벨 파일

```python
# YOLO 라벨 파일 형식
# image001.txt
0 0.092 0.090 0.037 0.027
0 0.131 0.092 0.036 0.019
0 0.163 0.092 0.026 0.019
```

#### 2단계: 한글 인식 및 매칭

**입력:** YOLO 라벨 + 원본 이미지  
**출력:** 인식 결과 JSON

```python
# 인식 결과 JSON
{
  "image": "image001.jpg",
  "syllables": [
    {
      "bbox": [141, 82, 212, 111],  # 픽셀 좌표
      "predicted": "상",
      "confidence": 0.95
    },
    {
      "bbox": [251, 83, 320, 103],
      "predicted": "쾌",
      "confidence": 0.92
    }
  ]
}
```

#### 3단계: JSON 라벨 파일 생성

**입력:** YOLO 라벨 + 인식 결과  
**출력:** JSON 라벨 파일

```python
# add_korean_labels.py 실행
# → image001_labels.json 생성
```

#### 4단계: 크롭 및 gt.txt 생성

**입력:** JSON 라벨 + 원본 이미지  
**출력:** 크롭된 이미지 + gt.txt

```python
# create_gt_from_json_labels.py 실행
# → finetune_images/image001_box0001.png 생성
# → gt_finetune.txt에 경로와 라벨 추가
```

### 전체 파이프라인 그래프

```
┌─────────────────────────────────────────────────────────────┐
│ 원본 데이터                                                   │
│                                                              │
│  Hangeul/train/                                              │
│  ├── images/image001.jpg  (원본 이미지)                      │
│  └── labels/image001.txt   (YOLO 라벨)                      │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│ 1. 한글 인식 모델 실행                                        │
│                                                              │
│  recognize_hangeul.py                                        │
│  → recognition_results.json                                  │
│                                                              │
│  {                                                           │
│    "image": "image001.jpg",                                 │
│    "syllables": [                                           │
│      {"bbox": [...], "predicted": "상"},                    │
│      {"bbox": [...], "predicted": "쾌"}                    │
│    ]                                                         │
│  }                                                           │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. 라벨 매칭 및 JSON 생성                                     │
│                                                              │
│  add_korean_labels.py                                        │
│  → labels/image001_labels.json                               │
│                                                              │
│  [                                                           │
│    {                                                         │
│      "box_id": 1,                                           │
│      "yolo_format": {...},                                  │
│      "korean_label": "상",                                  │
│      "confidence": 0.95                                     │
│    },                                                        │
│    ...                                                       │
│  ]                                                           │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. 크롭 및 gt.txt 생성                                        │
│                                                              │
│  create_gt_from_json_labels.py                               │
│                                                              │
│  → finetune_images/                                          │
│     ├── image001_box0001.png  (크롭된 이미지)              │
│     ├── image001_box0002.png                                │
│     └── ...                                                  │
│                                                              │
│  → gt_finetune.txt                                           │
│     /path/to/image001_box0001.png  상                        │
│     /path/to/image001_box0002.png  쾌                        │
│     ...                                                      │
└──────────────────┬───────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│ 최종 학습 데이터                                              │
│                                                              │
│  FileDataset (dataset.py)                                    │
│  → 이미지와 라벨 쌍으로 로드                                 │
│  → 모델 학습에 사용                                          │
└─────────────────────────────────────────────────────────────┘
```

---

## 주요 코드 위치

### 1. YOLO 좌표 변환
- **파일:** `learn-pre-word/add_korean_labels.py`
- **함수:** `yolo_to_bbox()`
- **기능:** YOLO 정규화 좌표 → 픽셀 좌표 변환

### 2. 라벨 매칭
- **파일:** `learn-pre-word/add_korean_labels.py`
- **함수:** `match_bboxes()`
- **기능:** YOLO 박스와 인식 결과 매칭 (IoU 기반)

### 3. JSON 라벨 생성
- **파일:** `learn-pre-word/add_korean_labels.py`
- **함수:** `add_korean_labels_to_yolo()`
- **기능:** YOLO 라벨 + 인식 결과 → JSON 라벨 파일

### 4. gt.txt 생성
- **파일:** `learn-pre-word/create_gt_from_json_labels.py`
- **함수:** `create_gt_from_json_labels()`
- **기능:** JSON 라벨 → 크롭된 이미지 + gt.txt

### 5. 데이터셋 로딩
- **파일:** `learnModel/dataset.py`
- **클래스:** `FileDataset`
- **기능:** gt.txt 파일 읽어서 이미지-라벨 쌍 로드

---

## 데이터 구조 요약

### 핵심 포인트

1. **YOLO 형식**: 정규화된 좌표 (0.0~1.0) 사용
2. **JSON 라벨**: YOLO 좌표 + 한글 라벨 + 메타데이터
3. **gt.txt**: 크롭된 이미지 경로 + 한글 라벨 (탭 구분)
4. **좌표 변환**: YOLO → 픽셀 좌표 변환 필요
5. **크롭 과정**: 바운딩 박스 영역을 개별 이미지로 저장

### 데이터 흐름 요약

```
원본 이미지
    ↓
YOLO Detection (바운딩 박스)
    ↓
한글 인식 (음절 단위)
    ↓
라벨 매칭 (IoU 기반)
    ↓
JSON 라벨 파일 생성
    ↓
바운딩 박스 크롭
    ↓
gt.txt 파일 생성
    ↓
학습 데이터셋 완성
```

---

## 참고 사항

### 좌표 시스템

- **YOLO 좌표**: 정규화된 값 (0.0~1.0), 중심점 기준
- **픽셀 좌표**: 절대 픽셀 값, 좌상단 기준
- **변환 필요**: 크롭 시 픽셀 좌표로 변환 필요

### 파일 명명 규칙

- **YOLO 라벨**: `{이미지명}.txt`
- **JSON 라벨**: `{이미지명}_labels.json`
- **크롭 이미지**: `{이미지명}_box{박스ID:04d}.png`

### 데이터 필터링

- **자모 제외**: 완성형 한글(가-힣)만 사용
- **빈 라벨 제외**: 한글 라벨이 없는 박스는 제외
- **IoU 임계값**: 기본 0.5 이상만 매칭

---

## 예시 코드

### YOLO 좌표 → 픽셀 좌표 변환

```python
def yolo_to_bbox(yolo_box, img_width, img_height):
    """
    YOLO 형식 좌표를 픽셀 좌표로 변환
    
    Args:
        yolo_box: [class, x_center, y_center, width, height]
        img_width: 이미지 너비
        img_height: 이미지 높이
    
    Returns:
        [x_min, y_min, x_max, y_max]
    """
    class_id, x_center, y_center, width, height = yolo_box
    
    # 픽셀 좌표로 변환
    x_center_px = x_center * img_width
    y_center_px = y_center * img_height
    width_px = width * img_width
    height_px = height * img_height
    
    # 바운딩 박스 경계 좌표
    x_min = int(x_center_px - width_px / 2)
    y_min = int(y_center_px - height_px / 2)
    x_max = int(x_center_px + width_px / 2)
    y_max = int(y_center_px + height_px / 2)
    
    # 이미지 경계 내로 제한
    x_min = max(0, x_min)
    y_min = max(0, y_min)
    x_max = min(img_width, x_max)
    y_max = min(img_height, y_max)
    
    return [x_min, y_min, x_max, y_max]
```

```

1. Clova AI의 Deep Text Recognition 을 기반 finetune을 진행행함
- ResNet Feature Extraction + BiLSTM + Attention
- 반복적인 finetune진행 1~7번까지 8번이 가장 좋은 성능의 모델임
- 사전학습모델 → 1model ….→8model

![finetune8_comparison_all.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/finetune8_comparison_all.png)

![finetune8_norm_ED.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/finetune8_norm_ED.png)

![finetune8_accuracy.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/finetune8_accuracy.png)

![finetune8_validation_loss.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/finetune8_validation_loss.png)

![finetune8_training_loss.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/finetune8_training_loss.png)

```markdown
# korean-syllable-finetune8 모델 그래프 기반 학습 결과 분석

## 📊 그래프 분석 요약

### 모델 정보
- **기반 모델**: `korean-syllable-finetune7/best_accuracy.pth` (Fine-tuning)
- **총 학습 시간**: 9.55시간 (30,000 iterations)
- **검증 주기**: 1,000 iterations마다

---

## 📈 메트릭별 상세 분석

### 1. Training Loss (학습 손실)

#### 📉 추세 분석

```
초기 (Iteration 0):     약 2.40
중기 (Iteration 10,000): 약 1.35
후기 (Iteration 20,000): 약 1.18
최종 (Iteration 30,000): 약 1.10
```

**주요 특징:**
- ✅ **지속적 감소**: 2.40 → 1.10으로 약 **54% 감소**
- ✅ **안정적인 학습**: 큰 변동 없이 부드럽게 감소
- ✅ **수렴 패턴**: 초기 급격한 감소 후 점진적으로 수렴

**단계별 분석:**

1. **초기 단계 (0-5,000 iterations)**
   - 가장 급격한 감소 구간
   - 2.40 → 1.60 (약 33% 감소)
   - Fine-tuning으로 인해 초기 손실이 상대적으로 낮음

2. **중기 단계 (5,000-15,000 iterations)**
   - 감소율이 둔화되지만 지속적 감소
   - 1.60 → 1.25 (약 22% 감소)
   - 안정적인 학습 진행

3. **후기 단계 (15,000-30,000 iterations)**
   - 매우 완만한 감소
   - 1.25 → 1.10 (약 12% 감소)
   - 모델이 수렴하는 단계

**해석:**
- 모델이 학습 데이터에 잘 적응하고 있음
- Fine-tuning으로 인해 초기부터 낮은 손실로 시작
- 과적합의 명확한 신호는 없음

---

### 2. Validation Loss (검증 손실)

#### 📊 추세 분석

```
초기 (Iteration 0):        약 2.58
초기 급락 (Iteration 3,000): 약 2.19
최저점 (Iteration 17,500):  약 2.08
최종 (Iteration 30,000):    약 2.12
```

**주요 특징:**
- ⚠️ **높은 변동성**: 학습 전반에 걸쳐 큰 폭의 변동
- ⚠️ **불안정한 수렴**: 최저점 이후 다시 상승
- 📉 **전체적 감소**: 2.58 → 2.12로 약 **18% 감소**

**단계별 분석:**

1. **초기 급락 (0-3,000 iterations)**
   - 2.58 → 2.19로 급격한 감소
   - Fine-tuning의 초기 효과

2. **변동 구간 (3,000-20,000 iterations)**
   - 큰 폭의 변동 반복
   - 최저점: 약 2.08 (17,500 iteration 근처)
   - 피크: 약 2.27 (4,500, 22,000 iteration 근처)

3. **후반부 불안정 (20,000-30,000 iterations)**
   - 28,000 iteration에서 급격한 상승 (약 2.27)
   - 최종적으로 2.12로 회복

**해석:**
- **과적합 신호**: Validation Loss의 높은 변동성
- **최적 시점**: 약 17,500 iteration에서 최저점 달성
- **불안정성**: 학습 후반부의 급격한 변동은 모델의 일반화 성능이 불안정함을 시사

---

### 3. Accuracy (정확도)

#### 📈 추세 분석

```
초기 (Iteration 0):        약 5.5%
초기 급상승 (Iteration 4,000): 약 16%
중기 (Iteration 12,000):   약 20%
최고점 (Iteration 24,000): 약 22.8% (23.17%)
최종 (Iteration 30,000):   약 20.5% (20.528%)
```

**주요 특징:**
- ✅ **전반적 향상**: 5.5% → 20.5%로 약 **3.7배 증가**
- ⚠️ **높은 변동성**: 학습 과정에서 큰 폭의 변동
- ⚠️ **후반부 하락**: 최고점 이후 최종 정확도 하락

**단계별 분석:**

1. **초기 급상승 (0-4,000 iterations)**
   - 5.5% → 16%로 급격한 향상
   - Fine-tuning의 초기 효과

2. **중기 변동 (4,000-18,000 iterations)**
   - 13.5% ~ 21.5% 사이 변동
   - 점진적 향상 추세
   - 약 5,000 iteration에서 일시적 하락 (13.5%)
   - 약 17,000 iteration에서 21.5% 달성

3. **최고점 달성 (18,000-24,000 iterations)**
   - 약 23,500 iteration에서 **최고 정확도 22.8% (23.17%)** 달성
   - 이 구간에서 비교적 안정적인 고성능 유지

4. **후반부 변동 (24,000-30,000 iterations)**
   - 약 25,000 iteration에서 20.8%로 하락
   - 약 28,000 iteration에서 16.5%로 급격한 하락
   - 최종적으로 20.5%로 회복

**해석:**
- **최고 성능**: 약 24,000 iteration에서 달성
- **과적합**: 최고점 이후 성능 하락
- **불안정성**: 후반부의 급격한 변동은 학습 불안정성 시사

---

### 4. Normalized Edit Distance (정규화된 편집 거리)

#### 📊 추세 분석

```
초기 (Iteration 0):        약 0.06
초기 급상승 (Iteration 4,000): 약 0.16
중기 (Iteration 12,000):   약 0.20
최고점 (Iteration 24,000): 약 0.225
최종 (Iteration 30,000):   약 0.21
```

**주요 특징:**
- ⚠️ **전반적 증가**: 0.06 → 0.21로 증가
- ⚠️ **높은 변동성**: 학습 전반에 걸쳐 큰 폭의 변동
- 📊 **Accuracy와 반대 패턴**: Accuracy가 향상되면서 Norm ED도 증가하는 특이한 패턴

**단계별 분석:**

1. **초기 급상승 (0-5,000 iterations)**
   - 0.06 → 0.16로 급격한 증가
   - 약 5,000 iteration에서 일시적 하락 (0.135)

2. **중기 변동 (5,000-15,000 iterations)**
   - 0.175 ~ 0.21 사이 변동
   - 약 12,000 iteration에서 0.20 달성

3. **최고점 달성 (15,000-24,000 iterations)**
   - 약 24,000 iteration에서 **최고 Norm ED 0.225** 달성
   - 이 시점이 Accuracy 최고점과 일치

4. **후반부 변동 (24,000-30,000 iterations)**
   - 약 28,000 iteration에서 급격한 하락 (0.17)
   - 최종적으로 0.21로 회복

**해석:**
- **Norm ED 증가의 의미**: 단일 음절 인식에서 Norm ED 계산 방식의 특성
- **Accuracy와의 관계**: Accuracy가 향상되면서 Norm ED도 증가하는 것은 계산 방식의 특성일 수 있음
- **변동성**: Validation Loss와 유사한 변동 패턴

---

## 🎯 종합 분석 및 결론

### 학습 성능 요약

| 메트릭 | 초기값 | 최고값 | 최종값 | 개선율 |
|--------|--------|--------|--------|--------|
| Training Loss | 2.40 | - | 1.10 | **54% 감소** ✅ |
| Validation Loss | 2.58 | 2.08 | 2.12 | **18% 감소** ⚠️ |
| Accuracy | 5.5% | **23.17%** | 20.53% | **3.7배 증가** ✅ |
| Norm ED | 0.06 | 0.23 | 0.21 | - (증가) ⚠️ |

### 주요 발견 사항

#### ✅ 긍정적 측면

1. **Fine-tuning 효과**
   - 사전 학습 모델 기반으로 초기 성능이 좋음
   - 빠른 수렴과 안정적인 Training Loss 감소

2. **성능 향상**
   - 정확도가 5.5%에서 23.17%로 약 4.2배 향상
   - Training Loss가 54% 감소

3. **학습 안정성 (Training)**
   - Training Loss가 지속적이고 부드럽게 감소
   - 큰 변동 없이 안정적으로 학습

#### ⚠️ 개선 필요 사항

1. **과적합 문제**
   - Validation Loss의 높은 변동성
   - 최고 정확도(23.17%) 이후 최종 정확도(20.53%)로 하락
   - 최적 시점(약 17,500 iteration) 이후 성능 저하

2. **일반화 성능 불안정**
   - Validation Loss가 완전히 수렴하지 않음
   - 후반부(28,000 iteration)의 급격한 변동
   - 모델의 일반화 성능이 불안정

3. **Early Stopping 미작동**
   - 최고 성능 달성 시점(약 24,000 iteration)에서 중단되지 않음
   - Patience 30 설정이 최적 시점을 놓침

---

## 💡 핵심 인사이트

### 1. 최적 모델 시점

**권장 모델**: `best_accuracy.pth`
- **시점**: 약 24,000 iteration
- **성능**: 23.17% 정확도, 0.23 Norm ED
- **이유**: 최고 성능 달성 시점의 모델

### 2. 학습 패턴 분석

**Training Loss vs Validation Loss:**
- Training Loss: 지속적 감소 (안정적)
- Validation Loss: 변동성 높음 (불안정)
- **해석**: 모델이 학습 데이터에는 잘 적응하지만, 일반화 성능이 불안정

**Accuracy 패턴:**
- 초기부터 지속적 향상
- 최고점 달성 후 하락
- **해석**: 과적합이 발생하기 시작

### 3. Fine-tuning 효과

- **초기 성능**: 5.5% (사전 학습 모델 기반)
- **최종 성능**: 20.5%
- **향상**: 약 3.7배
- **효과**: Fine-tuning으로 인한 빠른 수렴과 초기 성능 향상

---

## 🔧 권장 사항

### 1. 모델 선택

- ✅ **Best Accuracy 모델 사용**: `best_accuracy.pth` (23.17% 정확도)
- ❌ 최종 모델(20.53%)보다 성능이 우수
- 📊 최적 시점: 약 24,000 iteration

### 2. 학습 개선 방안

1. **Early Stopping 개선**
   - Patience를 5-10으로 감소
   - 또는 최고 성능 달성 시점(24,000 iteration)에서 수동 중단

2. **Learning Rate 조정**
   - 후반부 Learning Rate를 더 낮춤
   - Learning Rate Decay 주기를 조정

3. **정규화 강화**
   - Weight Decay 증가 (현재 0.0001)
   - Dropout 적용 고려
   - Data Augmentation 강화

4. **검증 주기 조정**
   - 현재 1,000 iteration → 500 iteration으로 단축
   - 더 자주 모니터링하여 최적 시점 포착

### 3. 데이터 품질 검토

- 학습 데이터 라벨 정확도 확인
- 검증 데이터 대표성 확인
- 데이터 불균형 문제 확인

---

## 📊 그래프별 핵심 포인트

### Training Loss 그래프
- ✅ **부드러운 감소**: 변동 없이 지속적 감소
- ✅ **수렴 패턴**: 후반부 완만한 감소로 수렴

### Validation Loss 그래프
- ⚠️ **높은 변동성**: 학습 전반에 걸쳐 큰 폭의 변동
- ⚠️ **최적 시점**: 약 17,500 iteration에서 최저점
- ⚠️ **후반부 불안정**: 28,000 iteration에서 급격한 상승

### Accuracy 그래프
- ✅ **전반적 향상**: 초기부터 지속적 향상
- ⚠️ **최고점 이후 하락**: 24,000 iteration 이후 성능 저하
- ⚠️ **후반부 변동**: 28,000 iteration에서 급격한 하락

### Normalized Edit Distance 그래프
- ⚠️ **전반적 증가**: 0.06 → 0.21로 증가
- ⚠️ **높은 변동성**: Accuracy와 유사한 변동 패턴
- 📊 **최고점 일치**: Accuracy 최고점과 동일한 시점

### 종합 비교 그래프 (comparison_all.png)
- **Training Loss**: 안정적 감소
- **Validation Loss**: 불안정한 변동
- **Accuracy**: 향상 후 하락
- **Norm ED**: 증가 추세

---

## 📝 최종 결론

`korean-syllable-finetune8` 모델은 `korean-syllable-finetune7` 모델을 기반으로 Fine-tuning하여 학습되었습니다.

### 성과
- ✅ 최고 정확도 **23.17%** 달성
- ✅ Training Loss **54% 감소**
- ✅ Fine-tuning으로 인한 빠른 수렴

### 한계
- ⚠️ 과적합으로 인한 성능 하락
- ⚠️ Validation Loss의 불안정성
- ⚠️ Early Stopping이 최적 시점에서 작동하지 않음

### 권장 사항
1. **Best Accuracy 모델 사용** (23.17% 정확도)
2. **Early Stopping 개선** (Patience 감소 또는 수동 중단)
3. **정규화 강화** (Weight Decay, Dropout 등)
4. **검증 주기 단축** (더 자주 모니터링)

---

## 📁 관련 파일

- **그래프 파일 위치**: `deep-text-recognition-benchmark/learnModel/training_plots/`
- **모델 경로**: `saved_models/korean-syllable-finetune8/`
- **학습 로그**: `saved_models/korean-syllable-finetune8/log_train.txt`
- **설정 파일**: `saved_models/korean-syllable-finetune8/opt.txt`

```

정확도가 23.17로 성능이 낮아 vgg, ctc 모델을 추가로 학습 후 앙상블 모델로 성능 향상 진행

![ensemble_improvement_chart.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/ensemble_improvement_chart.png)

![ensemble_detailed_comparison.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/ensemble_detailed_comparison.png)

![ensemble_performance_comparison.png](%EC%9D%BC%EA%B8%B0%EC%9E%A5%20%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A5%BC%20%EB%B0%94%ED%83%95%EC%9C%BC%EB%A1%9C%20finetune%20%EC%A7%84%ED%96%89/ensemble_performance_comparison.png)

```markdown
# 앙상블 모델 성능 분석 및 설명

## 📊 개요

단일 모델의 성능이 부족하여 VGG와 CTC 모델을 추가로 학습하고, 3개 모델을 앙상블하여 성능을 향상시켰습니다.

---

## 🎯 앙상블 구성 모델

### 1. VGG 모델 (VGG-BiLSTM-Attention)
- **아키텍처**: VGG Feature Extraction + BiLSTM + Attention
- **특징**: VGG 기반 특징 추출, 악필 데이터에 적합
- **학습 시간**: 1.76시간 (가장 짧음)

### 2. CTC 모델 (ResNet-BiLSTM-CTC)
- **아키텍처**: ResNet Feature Extraction + BiLSTM + CTC
- **특징**: Alignment-free, 불규칙한 글씨에 강함
- **학습 시간**: 6.97시간

### 3. Attention 모델 (ResNet-BiLSTM-Attention)
- **아키텍처**: ResNet Feature Extraction + BiLSTM + Attention
- **특징**: Alignment 학습, 정규화된 글씨에 강함
- **학습 시간**: 9.55시간

---

## 📈 개별 모델 성능 (Test 데이터셋, 641개 샘플)

| 모델 | 정확도 | Norm ED | 정답 개수 | 순위 |
|------|--------|---------|----------|------|
| **VGG** | **34.009%** ⭐ | 0.660 | 218개 | 1위 |
| **CTC** | 31.045% | 0.690 | 199개 | 2위 |
| **Attn** | 21.373% | 0.786 | 137개 | 3위 |

### 주요 발견

1. **VGG 모델이 가장 높은 성능**
   - VGG: 34.009% (1위)
   - CTC: 31.045% (2위)
   - Attn: 21.373% (3위)
   - **VGG가 CTC보다 약 3%p 높음**

2. **성능 차이**
   - VGG vs CTC: +2.964%p (VGG 우위)
   - VGG vs Attn: +12.636%p (VGG 우위)
   - CTC vs Attn: +9.672%p (CTC 우위)

3. **정답 개수 비교**
   - VGG: 218개 정답 (가장 많음)
   - CTC: 199개 정답
   - Attn: 137개 정답
   - **VGG가 CTC보다 19개 더 많이 맞춤**

---

## 🎯 앙상블 모델 성능

### 앙상블 방법: Weighted Voting (가중 투표)

| 메트릭 | 앙상블 성능 | 최고 단일 모델 (VGG) | 향상 폭 |
|--------|------------|---------------------|---------|
| **정확도** | **37.754%** ⭐ | 34.009% | **+3.745%p** |
| **Norm ED** | **0.622** | 0.660 | **-0.038** (개선) |
| **정답 개수** | **242개** | 218개 | **+24개** |

### 성능 향상 분석

1. **정확도 향상**
   - 앙상블: 37.754%
   - 최고 단일 모델 (VGG): 34.009%
   - **향상 폭: +3.745%p** (약 11% 상대적 향상)

2. **Norm ED 개선**
   - 앙상블: 0.622
   - 최고 단일 모델 (VGG): 0.660
   - **개선 폭: -0.038** (낮을수록 좋음)

3. **정답 개수 증가**
   - 앙상블: 242개
   - 최고 단일 모델 (VGG): 218개
   - **+24개 추가 정답**

---

## 📊 모델별 성능 비교 그래프

### 1. 정확도 비교

```
정확도 (%)
40% |                    ⭐ (앙상블: 37.75%)
    |
35% |    ⭐ (VGG: 34.01%)
    |
30% |    ⭐ (CTC: 31.05%)
    |
25% |
    |
20% |    ⭐ (Attn: 21.37%)
    |
    +----------------------------------------
      VGG    CTC    Attn    앙상블
```

### 2. Norm ED 비교 (낮을수록 좋음)

```
Norm ED
0.80 |    ⭐ (Attn: 0.786)
     |
0.75 |
     |
0.70 |    ⭐ (CTC: 0.690)
     |
0.65 |    ⭐ (VGG: 0.660)
     |
0.60 |                    ⭐ (앙상블: 0.622)
     +----------------------------------------
       VGG    CTC    Attn    앙상블
```

### 3. 정답 개수 비교

```
정답 개수
250 |                    ⭐ (앙상블: 242개)
    |
200 |    ⭐ (VGG: 218개)
    |    ⭐ (CTC: 199개)
    |
150 |
    |    ⭐ (Attn: 137개)
    |
    +----------------------------------------
      VGG    CTC    Attn    앙상블
```

---

## 💡 앙상블이 성능 향상에 도움이 되는 이유

### 1. 모델 다양성 (Diversity)

각 모델이 서로 다른 특성을 가짐:
- **VGG**: VGG 기반 특징 추출, 악필 데이터에 적합
- **CTC**: Alignment-free, 불규칙한 글씨에 강함
- **Attn**: Alignment 학습, 정규화된 글씨에 강함

### 2. 오류 보완 효과

한 모델이 틀린 경우, 다른 모델이 맞출 가능성:
- VGG가 틀린 경우: CTC 또는 Attn이 보완
- CTC가 틀린 경우: VGG 또는 Attn이 보완
- Attn이 틀린 경우: VGG 또는 CTC가 보완

### 3. 가중 투표 (Weighted Voting)

성능이 좋은 모델에 더 높은 가중치 부여:
- VGG: 높은 가중치 (가장 높은 성능)
- CTC: 중간 가중치 (두 번째로 높은 성능)
- Attn: 낮은 가중치 (보완 역할)

---

## 📈 앙상블 성능 향상 상세 분석

### 개별 모델 대비 향상 폭

| 기준 모델 | 앙상블 정확도 | 향상 폭 |
|----------|------------|---------|
| VGG (최고) | 37.754% | **+3.745%p** |
| CTC | 37.754% | **+6.709%p** |
| Attn | 37.754% | **+16.381%p** |

### 성능 향상 비율

- VGG 대비: **+11.0%** 상대적 향상
- CTC 대비: **+21.6%** 상대적 향상
- Attn 대비: **+76.7%** 상대적 향상

---

## 🎯 앙상블 작동 원리

### 1. 각 모델 독립적으로 예측

```
입력 이미지: "씨" (악필)

┌─────────────┐
│  VGG 모델   │ → 예측: "씨" (confidence: 0.85)
└─────────────┘

┌─────────────┐
│  CTC 모델   │ → 예측: "씨" (confidence: 0.72)
└─────────────┘

┌─────────────┐
│  Attn 모델  │ → 예측: "지" (confidence: 0.45)
└─────────────┘
```

### 2. 예측 결과 수집

```python
all_predictions = [
    ["씨", "씨", "지", ...],  # VGG 예측 결과
    ["씨", "씨", "씨", ...],  # CTC 예측 결과
    ["지", "씨", "지", ...]   # Attn 예측 결과
]

all_confidence_scores = [
    [0.85, 0.72, 0.45, ...],  # VGG confidence
    [0.72, 0.68, 0.55, ...],  # CTC confidence
    [0.45, 0.52, 0.38, ...]   # Attn confidence
]
```

### 3. 가중 투표로 최종 예측 결정

```python
# 가중치 설정
model_weights = {
    0: 0.45,  # VGG (가장 높은 성능)
    1: 0.40,  # CTC (두 번째로 높은 성능)
    2: 0.15   # Attn (보완 역할)
}

# 각 예측에 대한 가중치 합산
weighted_votes = {
    "씨": 0.45 * 0.85 + 0.40 * 0.72 = 0.3825 + 0.288 = 0.6705
    "지": 0.15 * 0.45 = 0.0675
}

# 최종 예측: "씨" (가장 높은 가중치)
```

---

## 📊 성능 비교 요약

### 전체 성능 비교표

| 모델 | 정확도 | Norm ED | 정답 개수 | 순위 |
|------|--------|---------|----------|------|
| **앙상블** | **37.754%** ⭐⭐⭐ | **0.622** | **242개** | **1위** |
| VGG (단일) | 34.009% | 0.660 | 218개 | 2위 |
| CTC (단일) | 31.045% | 0.690 | 199개 | 3위 |
| Attn (단일) | 21.373% | 0.786 | 137개 | 4위 |

### 성능 향상 요약

- **앙상블이 최고 단일 모델 (VGG) 대비 +3.745%p 향상**
- **앙상블이 최저 단일 모델 (Attn) 대비 +16.381%p 향상**
- **정답 개수 24개 추가 증가**

---

## 🎯 결론 및 권장 사항

### ✅ 앙상블 사용 권장

1. **성능 향상 확인**
   - 앙상블이 최고 단일 모델보다 **+3.745%p 향상**
   - 정답 개수 **24개 추가 증가**

2. **모델 다양성 확보**
   - 서로 다른 아키텍처의 모델 사용
   - 각 모델의 장점을 결합

3. **오류 보완 효과**
   - 한 모델이 틀린 경우, 다른 모델이 보완

### 📊 권장 앙상블 방법

**Weighted Voting (가중 투표):**
- VGG: 0.45 가중치 (가장 높은 성능)
- CTC: 0.40 가중치 (두 번째로 높은 성능)
- Attn: 0.15 가중치 (보완 역할)

### 🚀 앙상블 실행 방법

```bash
cd learn-pre-word

python ensemble_test.py \
    --hangeul_test_dir ../Hangeul/test \
    --model_paths \
        ../learnModel/saved_models/korean-syllable-finetune-vgg/best_accuracy.pth \
        ../learnModel/saved_models/korean-syllable-finetune-ctc/best_accuracy.pth \
        ../learnModel/saved_models/korean-syllable-finetune8/best_accuracy.pth \
    --exp_name ensemble-vgg-ctc-attn \
    --ensemble_method weighted_voting
```

---

## 📁 관련 파일

### 그래프 파일
- `learn-pre-word/ensemble_plots/ensemble_performance_comparison.png` - 기본 비교 그래프
- `learn-pre-word/ensemble_plots/ensemble_detailed_comparison.png` - 상세 비교 그래프
- `learn-pre-word/ensemble_plots/ensemble_improvement_chart.png` - 성능 향상 차트

### 결과 파일
- `learn-pre-word/ensemble_results/ensemble-vgg-ctc-attn_20251210_195731/ensemble_results.txt` - 앙상블 결과
- `learn-pre-word/ensemble_results/ensemble-vgg-ctc-attn_20251210_195731/detailed_results.txt` - 상세 결과

---

## 📊 그래프 이미지 상세 설명

### 1. ensemble_performance_comparison.png (기본 비교 그래프)

**그래프 구성:**
- **2개의 서브플롯** (좌우 배치)
  - 왼쪽: 정확도 비교 막대 그래프
  - 오른쪽: Norm ED 비교 막대 그래프

**왼쪽 그래프 (정확도):**
- X축: 모델 종류 (VGG 단일, CTC 단일, Attn 단일, 앙상블 3개 모델)
- Y축: 정확도 (%)
- 막대 색상:
  - VGG: 빨간색 (#FF6B6B)
  - CTC: 청록색 (#4ECDC4)
  - Attn: 파란색 (#45B7D1)
  - 앙상블: 노란색 (#FFD93D)
- 각 막대 위에 정확도 값 표시
- 앙상블 모델에 향상 폭 표시 (+3.745%p)

**오른쪽 그래프 (Norm ED):**
- X축: 모델 종류 (동일)
- Y축: Normalized Edit Distance (낮을수록 좋음)
- 막대 색상: 왼쪽 그래프와 동일
- 각 막대 위에 Norm ED 값 표시
- 앙상블 모델에 개선 폭 표시 (-0.038)

**핵심 정보:**
- 앙상블이 모든 단일 모델보다 우수한 성능을 보임
- 정확도와 Norm ED 모두에서 개선 확인

---

### 2. ensemble_detailed_comparison.png (상세 비교 그래프)

**그래프 구성:**
- **2x2 서브플롯** (4개의 그래프)
  - 상단 왼쪽: 정확도 비교
  - 상단 오른쪽: Norm ED 비교
  - 하단 왼쪽: 정답 개수 비교
  - 하단 오른쪽: 성능 향상 폭 비교

**상단 왼쪽 (정확도 비교):**
- 막대 그래프로 4개 모델의 정확도 비교
- 각 막대 위에 정확도 값 표시
- 앙상블이 가장 높은 막대

**상단 오른쪽 (Norm ED 비교):**
- 막대 그래프로 4개 모델의 Norm ED 비교
- 낮을수록 좋으므로 앙상블이 가장 낮은 막대
- 각 막대 위에 Norm ED 값 표시

**하단 왼쪽 (정답 개수 비교):**
- 막대 그래프로 4개 모델의 정답 개수 비교
- 전체 샘플 수: 641개
- 앙상블: 242개 (가장 많음)
- 각 막대 위에 정답 개수 표시

**하단 오른쪽 (성능 향상 폭):**
- 앙상블 모델의 성능 향상 폭만 표시
- 최고 단일 모델 (VGG) 대비 +3.745%p 향상
- 다른 단일 모델들은 0으로 표시 (기준선)

**핵심 정보:**
- 모든 메트릭에서 앙상블이 우수함
- 정확도, Norm ED, 정답 개수 모두 개선
- 구체적인 향상 폭 확인 가능

---

### 3. ensemble_improvement_chart.png (성능 향상 차트)

**그래프 구성:**
- **단일 그래프** (막대 그래프)
- 각 단일 모델과 앙상블 모델을 나란히 비교

**그래프 내용:**
- X축: 모델 종류 (VGG, CTC, Attn)
- 각 모델마다 2개의 막대:
  - 왼쪽 막대: 단일 모델 성능 (각 모델별 색상)
  - 오른쪽 막대: 앙상블 성능 (노란색, 동일)
- Y축: 정확도 (%)
- 각 막대 위에 정확도 값 표시
- 앙상블 막대에서 향상 폭을 화살표로 표시

**핵심 정보:**
- 각 단일 모델 대비 앙상블의 향상 폭을 명확히 비교
- VGG 대비: +3.745%p
- CTC 대비: +6.709%p
- Attn 대비: +16.381%p
- 모든 단일 모델보다 앙상블이 우수함을 시각적으로 확인

---

## 📸 그래프 이미지 활용 가이드

### 각 그래프의 용도

1. **ensemble_performance_comparison.png**
   - 빠른 성능 비교가 필요할 때
   - 정확도와 Norm ED를 한눈에 비교
   - 프레젠테이션용으로 적합

2. **ensemble_detailed_comparison.png**
   - 상세한 성능 분석이 필요할 때
   - 모든 메트릭을 종합적으로 비교
   - 리포트나 문서에 포함하기 적합

3. **ensemble_improvement_chart.png**
   - 성능 향상 폭을 강조하고 싶을 때
   - 각 단일 모델 대비 개선 효과를 명확히 보여줌
   - 성과 보고서에 적합

### 그래프 읽는 방법

1. **막대 그래프**: 높이가 높을수록 좋은 성능 (단, Norm ED는 낮을수록 좋음)
2. **색상 구분**: 각 모델을 색상으로 구분하여 쉽게 식별
3. **값 표시**: 각 막대 위에 정확한 수치 표시
4. **향상 폭**: 화살표와 숫자로 개선 정도 표시

---

## 📝 최종 결론

**앙상블 모델은 단일 모델보다 우수한 성능을 보입니다!**

- ✅ **정확도**: 37.754% (최고 단일 모델 대비 +3.745%p)
- ✅ **Norm ED**: 0.622 (최고 단일 모델 대비 -0.038 개선)
- ✅ **정답 개수**: 242개 (최고 단일 모델 대비 +24개)

**단일 모델로는 부족한 성능을 앙상블을 통해 크게 향상시켰습니다!** 🎉
```
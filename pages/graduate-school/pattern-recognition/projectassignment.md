# 프로젝트과제

| **알고리즘 (Algorithm)** | **유형** | **F1-Score** | **특징** |
| --- | --- | --- | --- |
| **LogRobust** | Deep Learning (Attention+Bi-LSTM) | **> 0.99** | 노이즈와 불안정한 로그 패턴에 매우 강함. 현시점 SOTA급. |
| **DeepLog** | Deep Learning (LSTM) | **0.96** | 로그를 자연어 문장처럼 처리. 실행 경로(Path) 예측에 탁월. |
| **LogAnomaly** | Deep Learning (Template2Vec) | **0.96 ~ 0.97** | 로그 템플릿의 의미(Semantic)를 벡터화하여 탐지 정확도 향상. |
| **Decision Tree** | Supervised ML | **0.998** | *지도 학습* 환경(정답 라벨이 완벽할 때)에서는 압도적이나, 실무 적용 어려움. |
| **SVM** | Supervised ML | **0.965** | 지도 학습 기반의 전통적 강자. |
| **Invariants Mining** | Unsupervised | **0.915** | 프로그램 실행 흐름의 불변(Invariant) 관계를 찾아냄. 해석력 좋음. |
| **Isolation Forest** | Unsupervised | **0.802** | 라벨 없이도 작동하며, 속도가 빠르고 가벼움. |
| **PCA** | Unsupervised | **0.769** | 차원 축소를 이용한 통계적 접근. 간단하지만 복잡한 패턴엔 취약. |

# 1. 파싱 및 저장

python log_specific_model_comparison.py --parse-only --save-parsed parsed_data.parquet

# 2. 저장된 데이터로 모델 학습

python log_specific_model_comparison.py --load-parsed parsed_data.parquet

1 . 데이터가 너무 많아 학습의 시간이 오래걸려 5만개 데이터로 성능 비교 실시

데이터가 너무 적어 성능 측정이 정확하지 않음

1. 데이터를 50만개로 변경하고 epoch를 20으로 늘려 실행

threshold가 정확하지 않아 성능 측정이 불명확함

1. 데이터 50만개, epochs 20, 목표 성능치 설정, optimize-threshold 설정

cd /Users/zzangdol/PycharmProjects/zzangdol/pattern/prelog

python log_specific_model_comparison.py \
--optimize-threshold \
--sample-size 500000 \
--epochs 20 \
--batch-size 64 \
--eval-sample-size 50000 \
--target-accuracy 0.70 \
--target-precision 0.50 \
--target-recall 0.60 \
--target-f1 0.55 \
--target-specificity 0.80

### 1. DeepLog

- 재현율: 99.97% (목표 달성)
- 정확도: 7.20% (목표 70% 미달)
- F1 점수: 13.43% (목표 55% 미달)
- 문제: 오탐 과다 (False Positive: 46,401개)

### 2. LogAnomaly (최고 성능)

- 정확도: 87.71% (목표 달성)
- 특이도: 93.99% (목표 달성)
- F1 점수: 7.33% (목표 55% 미달)
- 재현율: 6.75% (목표 60% 미달)
- 문제: 이상을 거의 탐지하지 못함 (False Negative: 3,356개)

### 3. LogRobust

- 정확도: 92.80% (목표 달성)
- 특이도: 100% (목표 달성)
- F1 점수: 0% (목표 55% 미달)
- 재현율: 0% (목표 60% 미달)
- 문제: 이상을 전혀 탐지하지 못함 (TP: 0개, FN: 3,599개)

threshold 값이 정확도가 맞지 않거나 f1점소가 너무 낮아서 찾지 못함

데이터를 늘리고 epochs를 30으로 늘림(outofmemory 발생)

python log_specific_model_comparison.py \
--load-split split_data \
--optimize-threshold \
--sample-size 1000000 \
--epochs 30 \
--batch-size 64 \
--eval-sample-size 50000 \
--target-accuracy 0.70 \
--target-precision 0.50 \
--target-recall 0.60 \
--target-f1 0.55 \
--target-specificity 0.80
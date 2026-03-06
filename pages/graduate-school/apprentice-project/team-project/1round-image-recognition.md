# 1차 이미지 인식

```
python learnModel/train_syllable.py \
  --exp_name korean-syllable-90pct-target \
  --train_data gt_syllable/gt_syllable_train_clustered_30pct.txt \
  --valid_data gt_syllable/gt_syllable_val.txt \
  --Transformation TPS \
  --FeatureExtraction ResNet \
  --SequenceModeling BiLSTM \
  --Prediction Attn \
  --num_iter 25000 \
  --batch_size 192 \
  --workers 8 \
  --lr 0.6 \
  --valInterval 500 \
  --total_data_usage_ratio 1.0
```

**주요 설정:**

- **학습률 (lr)**: 0.6 (낮음)
- **배치 크기**: 192
- **워커 수**: 8
- **총 반복 횟수**: 25,000
- **검증 주기**: 500 iteration마다
- **데이터 사용 비율**: 1.0 (100%)
- **Transformation**: TPS
- **모델**: ResNet-BiLSTM-Attn

**문제점:**

- 학습률이 0.6으로 낮아 학습 속도가 느렸습니다.

더 높은 학습률(1.0~1.5)로 재시작할까요?

2번째

python learnModel/train_syllable.py \
--exp_name korean-syllable-90pct-target \
--train_data gt_syllable/gt_syllable_train_clustered_30pct.txt \
--valid_data gt_syllable/gt_syllable_val.txt \
--Transformation TPS \
--FeatureExtraction ResNet \
--SequenceModeling BiLSTM \
--Prediction Attn \
--num_iter 25000 \
--batch_size 192 \
--workers 8 \
--lr 0.6 \
--valInterval 500 \
--total_data_usage_ratio 1.0

## **주요 설정:**

- **실험 이름**: korean-syllable-90pct-target (이미 존재하면 자동으로 -1, -2 등 추가)
- **학습 데이터**: gt_syllable/gt_syllable_train_clustered_30pct.txt (클러스터링된 30% 데이터)
- **검증 데이터**: gt_syllable/gt_syllable_val.txt (전체 검증 데이터)
- **학습률 (lr)**: 0.6 (낮은 학습률, 안정적 학습)
- **배치 크기**: 192
- **워커 수**: 8 (데이터 로딩 병렬 처리)
- **총 반복 횟수**: 25,000 iterations
- **검증 주기**: 500 iteration마다 정확도 확인
- **데이터 사용 비율**: 1.0 (100%, 전체 데이터 사용)
- **Transformation**: TPS (정확도 향상)
- **FeatureExtraction**: ResNet
- **SequenceModeling**: BiLSTM
- **Prediction**: Attn (Attention)
- **모델**: TPS-ResNet-BiLSTM-Attn
- **이미지 모드**: 흑백 (1채널, 기본값)
- **이미지 크기**: 32x100 (높이x너비)

## **예상 학습 정보:**

- **학습 데이터 샘플 수**: 약 35,327개 (클러스터링된 30% 데이터)
- **검증 데이터 샘플 수**: 약 13,584개
- **예상 1 epoch**: 약 184 iterations (35,327 / 192)
- **예상 총 epochs**: 약 136 epochs (25,000 / 184)
- **예상 학습 시간**: 약 17-18시간 (iteration당 약 2.5초 기준)

2차 학습시 17.7% 밖에 나오지 않음

## **비교표**

| 항목 | 이어서 학습 | Fine-tuning | 높은 학습률 재학습 |
| --- | --- | --- | --- |
| 모델 로드 방식 | strict=True | strict=False | strict=True |
| Iteration 시작 | 파일명에서 추출 | 항상 0 | 파일명에서 추출 |
| 레이어 일치 필요 | 필수 | 선택적 | 필수 |
| Optimizer 상태 | 새로 생성 | 새로 생성 | 새로 생성 |
| 학습률 | 새로 설정한 값 | 새로 설정한 값 | 새로 설정한 값 |
| 용도 | 같은 설정으로 계속 학습 | 다른 구조/데이터셋 | 빠른 재학습 |

3차

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learnModel && python train_syllable.py --exp_name korean-syllable-90pct-retrain-lr1.0 --saved_model saved_models/korean-syllable-90pct-target/best_accuracy.pth --lr 1.0 --num_iter 30000 --train_data ../gt_syllable/gt_syllable_train_clustered_30pct.txt --valid_data ../gt_syllable/gt_syllable_val.txt

한글 라벨링 실행

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word && python labeling_server.py

![image.png](../../../ai-learning/ai-advanced-course/week4-notes/image.png)

일기 글씨만 가지고 추가 finetuning

finetune 1차

cd deep-text-recognition-benchmark/learn-pre-word

python finetune_model.py \
--hangeul_dir ../Hangeul/train \
--pretrained_model saved_models/korean-syllable-90pct-retrain-lr1.0/best_accuracy.pth \
--exp_name korean-syllable-finetune \
--num_iter 10000 \
--valInterval 500 \
--lr 0.1 \
--batch_size 64

finetuning 후 valid set으로 성능 평가

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python evaluate_valid.py \
--hangeul_valid_dir ../Hangeul/valid \
--saved_model saved_models/korean-syllable-finetune/best_accuracy.pth \
--exp_name korean-syllable-finetune-valid

valid로 측정 결롸 22%로 매우 낮음

하지만 데이터가 너무 적어 train 데이터로 과적합 가능성이 있음

      데이터가 너무 적어 train, valid 데이터셋을 학습용으로 전환 후 test 데이터셋으로 성능 측정 진행으로 변경

early stopping, 정규화, lr 0.05로 조정하여 finetuning 진행

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python finetune_model2.py \
    --hangeul_train_dir ../Hangeul/train \
    --hangeul_valid_dir ../Hangeul/valid \
    --pretrained_model saved_models/korean-syllable-finetune/best_accuracy.pth \
    --exp_name korean-syllable-finetune2 \
    --lr 0.05 \
    --weight_decay 1e-4 \
    --early_stopping_patience 10 \
    --lr_decay_rate 0.5 \
    --lr_decay_interval 2000 \
    --min_lr 1e-6

미세 finetuning한 모델은 성능 측정

학습률일 0.1로 높여서 진행하니 결측치가 수렴하지 않음

학습률을 0.03으로 학습 시키지만 데이터가 너무 적어서 손실률이 줄지 않음

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python finetune_model3.py \
--hangeul_train_dir ../Hangeul/train \
--hangeul_valid_dir ../Hangeul/valid \
--pretrained_model saved_models/korean-syllable-finetune4/best_accuracy.pth \
--exp_name korean-syllable-finetune5 \
--lr 0.03

해당 finetune을 중지하고 데이터 증강 소스코드를 추가하여 재 학습 진행

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python finetune_model3.py \
--hangeul_train_dir ../Hangeul/train \
--hangeul_valid_dir ../Hangeul/valid

### **증강 방법 (OCR에 적합)**

1. 약간의 회전: -3~3도 (50% 확률)
2. 밝기 조정: 0.9~1.1배 (50% 확률)
3. 가우시안 노이즈: 작은 노이즈 추가 (30% 확률)
4. 약간의 스케일링: 0.95~1.05배 (30% 확률)

### **특징**

- 학습 시에만 적용: 검증/테스트 데이터에는 적용하지 않음
- OCR에 적합: 문자 가독성을 해치지 않는 수준
- 랜덤 적용: 매 epoch마다 다른 변형

## **현재 데이터 상황**

- 학습 데이터: 3,065개
- 검증 데이터: 341개
- 총: 3,406개
1. **증강 강도 감소**
- 회전: -3~3도 → **2~2도**
- 밝기: 0.9~1.1 → **0.95~1.05**
- 노이즈: 3 → **2**
- 스케일링: 0.95~1.05 → **0.98~1.02**
1. **안전성 개선**
- 최소 크기 보장 (1픽셀 이상)
- 크롭 좌표 검증
- 예외 처리 추가
1. **적용 확률 감소**
- 회전/밝기: 50% → **40%**
- 노이즈/스케일링: 30% → **20%**

train loss가 nan으로 되어 데이터 증강 변경

### **데이터 증강 재활성화**

- finetune_model3.py에서 --use_augmentation 플래그 활성화

### **더 안전한 증강 설정**

1. 회전: -2~2도 → -1.5~1.5도, 확률 40% → 30%
2. 밝기: 0.95~1.05 → 0.97~1.03, 확률 40% → 30%
3. 노이즈: 강도 2 → 1.5, 확률 20% → 15%
4. 스케일링: 0.98~1.02 → 0.99~1.01, 확률 20% → 15%

## **데이터 증가 효과**

- 원본 데이터: 3,065개
- 매 epoch마다 다른 변형 적용
- 효과적으로 데이터 다양성 증가

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python finetune_model3.py \
--hangeul_train_dir ../Hangeul/train \
--hangeul_valid_dir ../Hangeul/valid

train loss가 더이상 줄지않는 정체 현상을 보여 학습률을 수정하여 진행

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word

python finetune_model3.py \
--hangeul_train_dir ../Hangeul/train \
--hangeul_valid_dir ../Hangeul/valid \
--pretrained_model saved_models/korean-syllable-finetune4/best_accuracy.pth \
--exp_name korean-syllable-finetune5

### **학습률 조정**

- **이전**: 0.01 (너무 낮아 학습이 느릴 수 있음)
- **현재**: **0.02** (NaN 방지와 학습 속도 균형)
- **비교**: 0.05에서는 NaN 발생, 0.01은 너무 느림

### **현재 설정 요약**

- **학습률**: 0.02 (균형)
- **Gradient clipping**: 0.5 (NaN 방지)
- **데이터 증강**: 비활성화 (NaN 방지)
- **학습률 스케줄러**: 0.95배씩 5000 iteration마다 (완만한 감소)

## **현재 설정 분석**

현재 설정:

- 학습률: 0.02
- 학습률 스케줄러: 0.95배씩 5000 iteration마다 감소
- Gradient clipping: 0.5

이 설정의 효과:

- 초기: 0.02로 빠르게 학습
- 중반: 점진적으로 감소하여 안정화
- 후반: 낮은 학습률로 정밀 조정

## **예상 효과**

1. NaN 방지: 0.05보다 낮아 안정적
2. 학습 속도: 0.01보다 높아 loss 감소가 더 빠름
3. 학습률 정체 방지: 스케줄러로 학습률이 오래 유지됨

**일반적인 Loss vs Accuracy 관계 (한글 OCR 기준)**

| Train Loss | 예상 Accuracy | 설명 |
| --- | --- | --- |
| **> 4.0** | 0-20% | 초기 학습 단계 |
| **3.5-4.0** | 20-40% | 학습 진행 중 |
| **3.0-3.5** | 40-60% | 양호한 수준 |
| **2.5-3.0** | 60-80% | 우수한 수준 |
| **2.0-2.5** | **80-90%** | 매우 우수 |
| **< 2.0** | 90%+ | 거의 완벽 |

finetune3에서 추가로 학습을 진행하였으나 학습이 trainloss가 3.8에서 수렴하지 않아

finetune4로 신규 학습

**최적화된 하이퍼파라미터**

1. **학습률: 0.0005** (기존 0.02 → 40배 감소)
- 낮은 학습률로 안정적 수렴
1. **배치 크기: 128** (기존 64 → 2배 증가)
- 더 안정적인 gradient 계산
1. **학습률 감소 주기: 1500 iterations** (기존 5000 → 더 자주 감소)
- 더 빠른 학습률 조정
1. **학습률 감소율: 0.85** (기존 0.95 → 더 빠른 감소)
- 더 빠른 수렴
1. **Gradient clipping: 1.0** (기존 0.5 → 적절한 제한)
- Gradient 폭주 방지
1. **Early stopping patience: 30** (기존 20 → 증가)
- 조기 중단 방지

python finetune_model4.py \
--hangeul_train_dir ../Hangeul/train \
--hangeul_valid_dir ../Hangeul/valid \
--pretrained_model saved_models/korean-syllable-finetune5/best_accuracy.pth \
--exp_name korean-syllable-finetune7

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learn-pre-word && python finetune_model5.py --hangeul_train_dir ../Hangeul/train --hangeul_valid_dir ../Hangeul/valid --pretrained_model saved_models/korean-syllable-finetune7/best_accuracy.pth --exp_name korean-syllable-finetune8 --num_iter 30000 --valInterval 1000 

## **악필 인식 정확도 평가**

**1. 모델 성능 비교**

| 모델 | Test 정확도 | 개선율 |
| --- | --- | --- |
| finetune2 | 3.588% | 기준 |
| finetune4 | 3.588% | 변화 없음 |
| finetune7 | (미평가) | - |
| finetune8 | 21.373% | 약 6배 향상 |

**2. 악필 데이터 특성 고려**

악필 데이터의 난이도:

- 글자 형태가 일정하지 않음
- 변형이 많음
- 일반 OCR보다 낮은 정확도가 예상됨

**3. 객관적 평가**

### 긍정적 측면

1. 이전 대비 약 6배 향상 (3.588% → 21.373%)
2. 데이터 증강과 학습률 조정이 효과적
3. 일반화 성능 유지 (Valid 23.167% vs Test 21.373%)
4. 학습 완료 (30,000 iteration)

### 개선 필요 측면

1. 절대 정확도는 낮음 (21.373%)
2. 오답률 78.63%로 높음
3. 실용성 제한적 (자동화에는 부족)

**4. 실용성 평가**

### 현재 수준 (21.373%)

- 보조 도구로 활용 가능
- 후처리/검수 필요
- 완전 자동화는 어려움

### 개선 목표

- 30-40%: 보조 도구로 실용적
- 50-60%: 상당 부분 자동화 가능
- 70% 이상: 실용적 수준

**5. 결론 및 권장사항**

현재 21.373%는 악필 데이터 특성을 고려하면 합리적이며, 이전 대비 큰 개선입니다.

### 실용적 활용 방안

1. 1차 자동 인식 후 수동 검수
2. 높은 신뢰도 예측만 선별 사용
3. 후처리 규칙 적용

### 추가 개선 방안

1. 데이터 확대: 더 많은 악필 샘플 수집
2. 데이터 품질: 라벨 정확도 향상
3. 모델 개선: 앙상블, Transformer 등 시도
4. 전처리 강화: 이미지 품질 개선

**최종 평가**

악필 데이터에서 21.373%는:

- 이전 모델 대비 큰 개선
- 악필 특성상 합리적 수준
- 보조 도구로 활용 가능
- 완전 자동화에는 부족

현재 모델을 보조 도구로 사용하고, 지속적으로 데이터와 모델을 개선하는 것을 권장합니다.
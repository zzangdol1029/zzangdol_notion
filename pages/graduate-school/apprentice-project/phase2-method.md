# 2차 방식

1차 한글 인식에 3개의 1차 모델은 만듬

resnet, ctc, vgg 3개로 학습된 1차 모델에 각각 학습 방식으로 finetune 후 앙상블

1차 는

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learnModel && python train_syllable.py --exp_name korean-syllable-90pct-retrain-lr1.0 --saved_model saved_models/korean-syllable-90pct-target/best_accuracy.pth --lr 1.0 --num_iter 30000 --train_data ../gt_syllable/gt_syllable_train_clustered_30pct.txt --valid_data ../gt_syllable/gt_syllable_val.txt

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learnModel && python train_syllable_ctc_fast.py --num_iter 25000

cd /Users/zzangdol/paleo-rec/deep-text-recognition-benchmark/learnModel && python train_syllable_vgg_fast.py --num_iter 25000
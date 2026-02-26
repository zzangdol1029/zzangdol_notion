# GPU 셋팅

RADAR 프로젝트 폴더에서 

scp -rP 10101 /RADAR-1 [zzangdol@203.255.92.150](mailto:zzangdol@203.255.92.150):/home/zzangdol/RADAR-1 로 파일 복사

cd logbert_training 으로 이동 

chmod +x run_training_server.sh 실행권한 부여

pip install -r requirements.txt 필요한 pip lib 설치

# 1. GPU 확인 (이미 확인됨 ✅)

nvidia-smi

# 2. 데이터 파일 확인

ls ../preprocessing/output/preprocessed_logs_*.json | wc -l

# 3. 학습 실행

python3 train_server.py --config training_config_dgx.yaml

# 현재 transformers 버전 확인

python3 -c "import transformers; print(transformers.**version**)"

# transformers 업그레이드

pip3 install --upgrade transformers

# 또는 특정 버전 설치

pip3 install transformers==4.30.0

python3 train_server.py --config training_config_dgx.yaml

cd /home/zzangdol/RADAR-1/logbert_training
chmod +x run_training_background.sh
./run_training_background.sh

# 로그 확인

tail -f logs/training_*.log

# GPU 확인

watch -n 1 nvidia-smi
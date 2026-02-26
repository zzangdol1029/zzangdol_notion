# 머신러닝 특징 추출

## 1. 전통적(수작업) 특징 추출

1. 전처리
    - 그레이스케일 변환, 노이즈 제거(블러), 크기 정규화
    - 배경 제거(Thresholding, 배경 차분)
2. 관심 영역(ROI) 검출(인간이 추출할 특징을 정의)
    - 얼굴·귀 영역을 사전 정의된 템플릿, Haar cascade 등으로 탐지
3. 특징 계산
    - 형태(Shape): 귀 윤곽선 길이/너비 비율, Hu 모멘트
    - 텍스처(Texture): LBP(Local Binary Pattern) 히스토그램, GLCM 통계
    - 색상(Color): HSV 히스토그램, 컬러 비닝
    - 엣지(Edge): HOG(Histogram of Oriented Gradients)
    - 키포인트(Keypoint): SIFT/SURF/ORB 디스크립터
4. 벡터화 및 결합
    - 모든 특징을 하나의 벡터로 결합
    - 예시: `[ear_ratio, muzzle_ratio, lbp_hist…, hog_hist…, color_hist…]`
5. 분류기 학습
    - SVM, 랜덤포레스트, k-NN 등에 벡터 입력
    - 교차검증으로 성능 평가 및 불필요한 특징 제거
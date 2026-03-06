# Titanic Survival Prediction

**1. 탐색적 데이터 분석 (EDA) - 필수**

**딥러닝에서도 반드시 필요한 이유:**

- **데이터 품질 확인**: 결측치, 이상치, 데이터 분포 파악
- **특징 이해**: 각 변수가 타겟과 어떤 관계를 가지는지 파악
- **모델 설계 가이드**: 네트워크 구조와 활성화 함수 선택에 영향

**타이타닉 예시에서 확인한 것들:**

*# 성별별 생존률 분석*

- 여성 생존률: 74.2%
- 남성 생존률: 18.9%

*# → 딥러닝 모델도 이 패턴을 학습해야 함*

*# 객실 등급별 생존률 분석*

- 1등석: 62.9%
- 3등석: 24.2%

*# → 계층적 특징을 모델이 인식해야 함*

**2. Feature Engineering - 핵심**

**딥러닝에서도 중요한 이유:**

- **원시 데이터의 한계**: 딥러닝도 의미 있는 특징이 필요
- **학습 효율성**: 잘 설계된 특징으로 더 빠른 수렴
- **해석 가능성**: 모델이 무엇을 학습했는지 이해 가능

**타이타닉에서 수행한 Feature Engineering:**

*# 나이 그룹화*

df['AgeGroup'] = pd.cut(df['Age'], bins=[0,10,20,30,40,50,60,70,80,90])

*# 가족 크기 생성*

df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

*# 이름에서 호칭 추출*

df['Title'] = df['Name'].str.extract(' ([A-Za-z]+)\.')

**3. 데이터 전처리 - 필수**

**딥러닝에서 반드시 필요한 부분:**

- **정규화/표준화**: 신경망의 안정적인 학습을 위해 필수
- **결측치 처리**: 딥러닝 모델도 결측치를 직접 처리할 수 없음
- **범주형 변수 인코딩**: 원-핫 인코딩, 임베딩 등

**4. 특징 선택 (Feature Selection) - 중요**

**딥러닝에서도 필요한 이유:**

- **차원의 저주**: 불필요한 특징은 오히려 성능 저하
- **과적합 방지**: 특히 작은 데이터셋에서 중요
- **계산 효율성**: 학습 시간과 메모리 사용량 감소

**타이타닉에서 확인한 상관관계:**

*# Pclass와 Cabin의 높은 상관관계*

*# → 중복 정보 제거로 모델 성능 향상*

**5. 모델 성능 분석 - 필수**

**딥러닝에서도 동일하게 적용:**

- **교차 검증**: 과적합 방지와 일반화 성능 평가
- **성능 지표**: 정확도, 정밀도, 재현율 등
- **학습 곡선**: 훈련/검증 손실로 학습 상태 모니터링

**6. 딥러닝에서 추가로 필요한 분석**

**전통적 ML과 다른 점:**

*# 1. 하이퍼파라미터 튜닝*

- 학습률, 배치 크기, 드롭아웃 비율 등

*# 2. 네트워크 구조 실험*

- 레이어 수, 뉴런 수, 활성화 함수 등

*# 3. 정규화 기법 적용*

- L1/L2 정규화, 드롭아웃, 배치 정규화 등

*# 4. 학습 과정 모니터링*

- 손실 함수, 그래디언트, 가중치 분포 등

**결론:**

**타이타닉 분석의 모든 단계가 딥러닝에서도 필요합니다:**

1. **✅ EDA**: 데이터 이해와 모델 설계 가이드
2. **✅ Feature Engineering**: 의미 있는 특징 생성
3. **✅ 전처리**: 정규화, 결측치 처리, 인코딩
4. **✅ 특징 선택**: 차원 축소와 성능 향상
5. **✅ 성능 평가**: 교차 검증과 지표 분석

**딥러닝의 장점:**

- 자동 특징 학습 가능
- 복잡한 비선형 관계 학습
- 대용량 데이터 처리 능력

**하지만 여전히 필요한 것:**

- **도메인 지식**: 어떤 특징이 중요한지 이해
- **데이터 품질**: 깨끗한 데이터가 최고의 모델보다 중요
- **적절한 전처리**: 모델이 학습할 수 있는 형태로 변환

**딥러닝은 "마법"이 아니라 "도구"**이며, 좋은 도구를 사용하려면 여전히 데이터 분석의 기본기가 필요합니다!

## **자연어 처리에서 필요한 데이터 분석 방식**

**1. 탐색적 데이터 분석 (EDA) - 필수**

**텍스트 데이터의 특성 파악:**

*# 텍스트 길이 분석*

text_lengths = [len(text.split()) for text in texts]

plt.hist(text_lengths)

*# 단어 빈도 분석*

word_counts = Counter(all_words)

most_common = word_counts.most_common(20)

*# 클래스별 텍스트 분포*

sentiment_distribution = df['sentiment'].value_counts()

**자연어에서 확인해야 할 것들:**

- **텍스트 길이 분포**: 너무 짧거나 긴 텍스트 확인
- **단어 빈도**: 불용어(stopwords)와 중요 단어 구분
- **클래스 불균형**: 긍정/부정 비율 등
- **언어적 특성**: 문법, 어조, 스타일 등

**2. Feature Engineering - 핵심**

**텍스트 전처리와 특징 생성:**

*# 1. 텍스트 정제*

**def** clean_text(text):

text = re.sub(**r**'[^a-zA-Z\s]', '', text)  *# 특수문자 제거*

text = text.lower()  *# 소문자 변환*

return text

*# 2. 토큰화*

from nltk.tokenize import word_tokenize

tokens = word_tokenize(text)

*# 3. 불용어 제거*

from nltk.corpus import stopwords

stop_words = set(stopwords.words('english'))

filtered_tokens = [word for word in tokens if word not in stop_words]

*# 4. 어간 추출/표제어 추출*

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

stemmed = [stemmer.stem(word) for word in tokens]

*# 5. N-gram 생성*

from sklearn.feature_extraction.text import CountVectorizer

vectorizer = CountVectorizer(ngram_range=(1, 2))  *# 1-gram, 2-gram*

**3. 텍스트 벡터화 - 핵심**

**자연어 처리의 핵심 전처리:**

*# 1. TF-IDF 벡터화*

from sklearn.feature_extraction.text import TfidfVectorizer

tfidf = TfidfVectorizer(max_features=10000)

X_tfidf = tfidf.fit_transform(texts)

*# 2. Word2Vec 임베딩*

from gensim.models import Word2Vec

model = Word2Vec(sentences, vector_size=100, window=5, min_count=1)

*# 3. 사전 훈련된 임베딩 사용*

import torch

from transformers import BertTokenizer

tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')

**4. 데이터 품질 분석 - 매우 중요**

**텍스트 데이터의 품질 확인:**

*# 1. 결측치 확인*

missing_data = df.isnull().sum()

*# 2. 중복 텍스트 확인*

duplicate_texts = df['text'].duplicated().sum()

*# 3. 텍스트 길이 이상치 확인*

text_lengths = df['text'].str.len()

Q1 = text_lengths.quantile(0.25)

Q3 = text_lengths.quantile(0.75)

IQR = Q3 - Q1

outliers = text_lengths[(text_lengths < Q1 - 1.5*IQR) |

(text_lengths > Q3 + 1.5*IQR)]

*# 4. 언어 일관성 확인*

from langdetect import detect

languages = [detect(text) for text in texts]

**5. 특징 선택 - 중요**

**텍스트 특징의 중요도 분석:**

*# 1. TF-IDF 가중치 분석*

feature_names = tfidf.get_feature_names_out()

tfidf_scores = X_tfidf.mean(axis=0).A1

important_features = sorted(zip(feature_names, tfidf_scores),

key=**lambda** x: x[1], reverse=True)[:20]

*# 2. 카이제곱 검정으로 특징 선택*

from sklearn.feature_selection import chi2, SelectKBest

selector = SelectKBest(chi2, k=5000)

X_selected = selector.fit_transform(X_tfidf, y)

*# 3. 모델 기반 특징 중요도*

from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier()

rf.fit(X_tfidf, y)

feature_importance = rf.feature_importances_

**6. 자연어 처리 특화 분석**

**텍스트 데이터만의 고유한 분석:**

*# 1. 감정 분석*

from textblob import TextBlob

sentiment_scores = [TextBlob(text).sentiment.polarity for text in texts]

*# 2. 개체명 인식 (NER)*

import spacy

nlp = spacy.load("en_core_web_sm")

entities = [nlp(text).ents for text in texts]

*# 3. 키워드 추출*

from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(max_features=100, ngram_range=(1, 2))

keywords = vectorizer.fit_transform(texts)

*# 4. 토픽 모델링*

from sklearn.decomposition import LatentDirichletAllocation

lda = LatentDirichletAllocation(n_components=10)

topic_model = lda.fit(X_tfidf)

**7. 딥러닝 모델을 위한 추가 전처리**

**신경망 모델 특화 전처리:**

*# 1. 시퀀스 패딩*

from tensorflow.keras.preprocessing.sequence import pad_sequences

padded_sequences = pad_sequences(tokenized_texts, maxlen=100, padding='post')

*# 2. 어휘 사전 생성*

from tensorflow.keras.preprocessing.text import Tokenizer

tokenizer = Tokenizer(num_words=10000)

tokenizer.fit_on_texts(texts)

word_index = tokenizer.word_index

*# 3. 임베딩 매트릭스 생성*

embedding_matrix = np.zeros((len(word_index) + 1, embedding_dim))

for word, i in word_index.items():

if word in word2vec_model:

embedding_matrix[i] = word2vec_model[word]

**8. 성능 평가 - 필수**

**자연어 처리 모델 평가:**

*# 1. 교차 검증*

from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X_tfidf, y, cv=5)

*# 2. 분류 리포트*

from sklearn.metrics import classification_report

print(classification_report(y_test, y_pred))

*# 3. 혼동 행렬*

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

*# 4. ROC 곡선*

from sklearn.metrics import roc_auc_score

auc_score = roc_auc_score(y_test, y_pred_proba)

**자연어 처리에서 더욱 중요한 이유:**

1. **텍스트의 복잡성**: 구조화되지 않은 데이터
2. **언어적 다양성**: 문법, 어조, 스타일의 차이
3. **노이즈의 존재**: 오타, 특수문자, 이모티콘 등
4. **의미의 모호성**: 문맥에 따른 의미 변화
5. **도메인 특화**: 의료, 법률, 기술 등 분야별 용어

**결론:**

**자연어 처리에서는 타이타닉 분석보다 더욱 정교한 데이터 분석이 필요합니다:**

- **✅ 기본 EDA**: 텍스트 길이, 단어 빈도, 클래스 분포
- **✅ 고급 전처리**: 토큰화, 정규화, 불용어 제거, 어간 추출
- **✅ 벡터화**: TF-IDF, Word2Vec, 사전 훈련된 임베딩
- **✅ 특징 선택**: 키워드 추출, 토픽 모델링, 중요도 분석
- **✅ 품질 관리**: 언어 일관성, 중복 제거, 이상치 처리

**자연어 처리는 "텍스트를 숫자로 변환하는 예술"**이며, 이 과정에서 데이터 분석의 모든 기법이 필요합니다!
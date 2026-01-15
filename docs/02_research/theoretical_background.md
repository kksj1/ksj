# 🔬 Research Team - Theoretical Background & Literature Review

## 📚 문헌 고찰 개요

본 문서는 Cross-Regional Transformer 연구의 이론적 배경을 정리한다.

---

## 1️⃣ BuildingsBench: 핵심 벤치마크 논문

### 📖 논문 정보
- **제목**: BuildingsBench: A Large-Scale Dataset of 900K Buildings and Benchmark for Short-Term Load Forecasting
- **학회**: NeurIPS 2023 Datasets & Benchmarks Track
- **기관**: NREL (National Renewable Energy Laboratory)
- **GitHub**: https://github.com/NREL/BuildingsBench

### 🎯 BuildingsBench의 목적

BuildingsBench는 **대규모 사전 학습**과 **벤치마킹**을 통해 건물 부하 예측(STLF)의 일반화 성능을 평가하는 플랫폼이다.

**핵심 연구 질문**:
- 대규모 합성 데이터(Buildings-900K)로 사전 학습된 모델이 실제 건물에서 얼마나 잘 작동하는가?
- Zero-shot 전이 학습이 건물 부하 예측에 효과적인가?
- 데이터셋 규모와 일반화 성능 간의 관계는?

### 📊 Buildings-900K 데이터셋

**규모**:
- 900,000개 건물
- 미국 전체 건물 재고(building stock)의 통계적 대표성 확보
- 합성 데이터(Synthetic data)와 실제 데이터(Real data) 혼합

**특징**:
- 상업용(Commercial) 및 주거용(Residential) 건물 포함
- 시간별(hourly) 전력 부하 데이터
- 다양한 기후 지역, 건물 유형, 사용 패턴 반영

**평가 데이터**:
- 1,900개 이상의 실제 건물
- 7개 공개 데이터셋에서 수집
- 상업용 및 주거용 건물 구분

### 🤖 Transformer 아키텍처

BuildingsBench는 **Transformer 기반 시계열 모델**을 사용한다.

**모델 변형**:
1. **Transformer-S (Small)**: 3M parameters
2. **Transformer-M (Medium)**: 17M parameters
3. 다양한 스케일에서 성능 평가

**사전 학습 방식**:
- Buildings-900K에서 Self-supervised Learning
- Masked Time Series Modeling 또는 Autoregressive Pretraining
- 미국 건물 데이터 전체를 학습

**Zero-shot Transfer**:
- 사전 학습 후 가중치 고정
- Fine-tuning 없이 새로운 건물에 바로 적용
- 일반화 능력 테스트

### 📈 주요 발견 (Key Findings)

1. **상업용 건물에서의 강력한 성능**
   - 합성 데이터로 학습한 모델이 실제 상업용 건물에서 우수한 성능
   - Distribution shift가 주거용보다 작음

2. **데이터 규모와 성능의 Power-law 관계**
   - 데이터셋 크기 증가 → 일반화 성능 향상
   - 하지만 Diminishing returns (수익 체감)
   - 일정 규모 이상에서는 성능 개선 둔화

3. **주거용 vs 상업용 차이**
   - 상업용 건물: 더 규칙적이고 예측 가능
   - 주거용 건물: 더 불규칙하고 개인별 차이 큼

### 📐 평가 지표

BuildingsBench에서 사용하는 주요 지표:

1. **MAPE (Mean Absolute Percentage Error)**
   - 백분율 오차의 평균
   - 해석 용이성
   - 본 연구의 주요 지표

2. **nRMSE (normalized Root Mean Squared Error)**
   - 정규화된 제곱근 평균 제곱 오차
   - 큰 오차에 민감

3. **MAE (Mean Absolute Error)**
   - 절대 오차의 평균
   - 이상치에 강건

---

## 2️⃣ Transformer 아키텍처 이론

### 🧠 Transformer의 핵심 메커니즘

**Self-Attention**:
```
Attention(Q, K, V) = softmax(QK^T / √d_k) V
```

- Query, Key, Value를 통해 시간적 의존성 학습
- 장기 의존성(Long-range dependencies) 포착
- 병렬 처리 가능

**Positional Encoding**:
- 시계열의 순서 정보 주입
- Sine/Cosine 함수 또는 학습 가능한 임베딩

**Multi-head Attention**:
- 여러 Attention head를 병렬로 사용
- 다양한 시간적 패턴 동시 학습

### 🏢 건물 부하 예측에서의 Transformer 장점

1. **장기 의존성 포착**
   - 하루 전, 일주일 전 패턴 반영
   - 계절성, 주기성 학습

2. **병렬 처리**
   - RNN/LSTM보다 학습 속도 빠름
   - 대규모 데이터셋 학습 효율적

3. **일반화 능력**
   - 사전 학습 후 Zero-shot 전이 가능
   - 다양한 건물 유형에 적용

---

## 3️⃣ Zero-shot Transfer Learning

### 📚 개념 정의

**Zero-shot Learning**:
- 모델이 학습 중 본 적 없는 데이터에 대해 예측
- Fine-tuning 또는 재학습 없이 적용
- 사전 학습된 지식의 일반화 능력 평가

**Transfer Learning vs Zero-shot**:
- Transfer Learning: Source domain → Target domain (Fine-tuning 포함)
- Zero-shot: Source domain → Target domain (Fine-tuning 없음)

### 🌍 Cross-Regional Transfer

**정의**:
- 한 지역(Region)에서 학습한 모델을 다른 지역에 적용
- 본 연구: 미국 → 한국

**도전 과제**:
1. **기후 차이**: 온도, 습도, 계절성
2. **문화적 차이**: 생활 패턴, 근무 시간
3. **건물 특성 차이**: 설계, 단열, 설비
4. **데이터 분포 차이**: Distribution shift

**가설**:
- 건물 부하의 기본 패턴은 지역을 넘어 유사할 수 있음
- Transformer가 이러한 공통 패턴을 학습했다면 Zero-shot 가능

---

## 4️⃣ Short-Term Load Forecasting (STLF)

### 📊 문제 정의

**목표**: 향후 24시간(1일)의 건물 전력 부하 예측

**입력**:
- 과거 N일의 시간별 부하 데이터
- (선택) 날씨 데이터, 시간 특성

**출력**:
- 다음 24시간의 예측 부하

**수식**:
```
ŷ_{t+1:t+24} = f(y_{t-N:t}, X_{t-N:t+24})
```
- ŷ: 예측 부하
- y: 과거 부하
- X: 외생 변수 (날씨 등)
- f: Transformer 모델

### ⚙️ 실무 중요성

1. **에너지 관리**: 수요 예측 → 공급 최적화
2. **비용 절감**: 피크 부하 관리
3. **그리드 안정성**: 전력망 균형 유지
4. **재생 에너지 통합**: 예측 불확실성 완화

---

## 5️⃣ 본 연구와 BuildingsBench의 차이

### 🔄 BuildingsBench (원 논문)

**초점**:
- 미국 내 일반화 (Within-US generalization)
- 합성 데이터 → 실제 데이터 전이
- 데이터 규모의 영향 분석

**데이터**:
- 학습: Buildings-900K (미국 건물)
- 평가: 미국 실제 건물 1,900개

**결과**:
- 상업용 건물 MAPE: 다양 (논문 참조)
- 주거용 건물: 상업용보다 높은 오차

### 🌏 본 연구 (Cross-Regional Study)

**초점**:
- 국가 간 일반화 (Cross-Regional generalization)
- 미국 학습 모델 → 한국 데이터 적용
- **데이터 특성**이 성능에 미치는 영향

**데이터**:
- 학습: Buildings-900K (미국 건물) - 고정
- 평가 1: 미국 건물 (MAPE ~19%)
- 평가 2: 한국 건물 (MAPE ~13%) ← **새로운 지역**

**연구 질문**:
- 왜 한국 데이터에서 오차가 더 낮은가?
- 모델의 우월성인가, 데이터의 단순성인가?
- Cross-Regional 전이 학습의 조건은?

### 🎯 핵심 차별점

| 항목 | BuildingsBench | 본 연구 |
|------|----------------|---------|
| 지역 | 미국 only | 미국 + 한국 |
| 목적 | 벤치마크 구축 | Cross-Regional 분석 |
| 초점 | 데이터 규모 | 데이터 특성 |
| 기여 | 대규모 데이터셋 | 국제 비교 연구 |
| 해석 | 일반화 능력 | 데이터 복잡도 영향 |

**중요**: 본 연구는 BuildingsBench를 **재현**하는 것이 아니라 **확장**하는 것이다.

---

## 6️⃣ 데이터 복잡도와 예측 오차

### 📉 가설: 데이터 복잡도 → 예측 난이도

**복잡도 지표**:
1. **분산(Variance)**: 부하 변동 크기
2. **엔트로피(Entropy)**: 패턴 불확실성
3. **자기상관(Autocorrelation)**: 시계열 규칙성
4. **이상치 빈도**: 예측 불가능한 사건
5. **계절성 강도**: 주기 패턴의 명확성

**예상 관계**:
- 낮은 복잡도 → 낮은 MAPE (한국 데이터)
- 높은 복잡도 → 높은 MAPE (미국 데이터)

### 🔍 본 연구의 분석 계획

1. **기술 통계 비교**
   - 평균, 표준편차, 왜도, 첨도
   - 미국 vs 한국 데이터

2. **시계열 특성 분석**
   - ACF (Autocorrelation Function)
   - PACF (Partial Autocorrelation Function)
   - 계절성 분해

3. **예측 오차 패턴 분석**
   - 시간대별 MAPE
   - 요일별, 계절별 오차
   - 오차와 데이터 특성의 상관관계

---

## 7️⃣ 연구 가설의 이론적 근거

### H1: Cross-Regional 적용 가능성

**이론적 근거**:
- Transformer의 Self-attention은 시간적 패턴을 학습
- 건물 부하의 기본 주기(일간, 주간)는 지역 무관
- 대규모 사전 학습으로 robust한 표현 학습

**선행 연구**:
- BuildingsBench: 미국 내 다양한 건물에서 일반화 확인
- Transfer Learning 문헌: 사전 학습 모델의 도메인 전이 성공 사례

### H2: 데이터 복잡도가 오차 결정

**이론적 근거**:
- 예측 난이도는 데이터 자체의 불확실성에 의존
- 모델이 아무리 우수해도 stochastic한 데이터는 예측 한계
- Information theory: 낮은 엔트로피 → 높은 예측 가능성

**선행 연구**:
- BuildingsBench: 상업용(규칙적) vs 주거용(불규칙) 오차 차이
- Time series 문헌: 데이터 복잡도와 예측 성능의 관계

### H3: 데이터 의존성 > 모델 능력

**이론적 근거**:
- 모델 고정 상태에서 오차 변화 → 데이터 영향 직접 측정
- No Free Lunch Theorem: 모든 데이터에 최적인 모델은 없음
- 데이터 품질이 AI 성능의 핵심 (Data-centric AI)

**실험 설계**:
- 동일 모델, 다른 데이터 → 데이터 효과 분리
- 인과 추론: 데이터가 독립 변수, 성능이 종속 변수

---

## 8️⃣ 관련 연구 (Related Work)

### 🏢 건물 부하 예측

1. **전통적 방법**:
   - ARIMA, SARIMA: 시계열 통계 모델
   - SVR: Support Vector Regression
   - 한계: 복잡한 비선형 패턴 포착 어려움

2. **딥러닝 방법**:
   - LSTM, GRU: RNN 기반 모델
   - CNN: 1D Convolution for time series
   - 한계: 장기 의존성, 학습 속도

3. **Transformer 기반**:
   - BuildingsBench (2023): 대규모 사전 학습
   - Informer (2021): Long sequence forecasting
   - 장점: 장기 의존성, 병렬 처리

### 🌍 Transfer Learning in Time Series

1. **Domain Adaptation**:
   - Source domain과 Target domain 간 분포 차이 완화
   - Adversarial training, Feature alignment

2. **Zero-shot Learning**:
   - Meta-learning: Learn to learn
   - Few-shot adaptation: 소량 데이터로 Fine-tuning

3. **Cross-Regional Studies**:
   - 대부분 기후 예측, 교통 예측
   - 건물 부하에서는 드물다 → **본 연구의 기여**

---

## 9️⃣ Data-Centric AI 관점

### 📊 Data-Centric vs Model-Centric

**Model-Centric AI** (전통적):
- 데이터 고정, 모델 개선
- 하이퍼파라미터 튜닝, 아키텍처 탐색
- "더 좋은 모델"

**Data-Centric AI** (최근 트렌드):
- 모델 고정, 데이터 개선
- 데이터 품질, 라벨링, 증강
- "더 좋은 데이터"

**본 연구의 위치**:
- 모델 고정 (Transformer frozen)
- 데이터 변경 (미국 → 한국)
- **Data-Centric 관점에서 성능 차이 해석**

### 🎓 학술적 의의

본 연구는 다음을 보여준다:
1. 모델 성능은 **데이터 품질**에 크게 의존
2. Cross-Regional 일반화는 **데이터 유사성**에 달려 있음
3. 실무에서는 **데이터 관리**가 모델 선택만큼 중요

---

## 🔟 다음 단계: Development Team

Research Team이 정리한 이론을 바탕으로:
1. BuildingsBench Transformer 모델 로드
2. 미국 건물 데이터 입력 → MAPE 계산
3. 한국 건물 데이터 입력 → MAPE 계산
4. 데이터 복잡도 지표 계산
5. 결과 비교 및 시각화

---

## 📚 참고 문헌

1. **BuildingsBench (NeurIPS'23)**
   - Paper: [BuildingsBench: A Large-Scale Dataset of 900K Buildings and Benchmark for Short-Term Load Forecasting](https://arxiv.org/html/2307.00142v3)
   - GitHub: https://github.com/NREL/BuildingsBench
   - Dataset: [OpenEI Data Submission](https://data.openei.org/submissions/5859)

2. **Transformer 원 논문**
   - Vaswani et al. (2017). "Attention is All You Need". NeurIPS.

3. **Time Series Forecasting**
   - Informer (2021): Zhou et al., "Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting"

4. **Transfer Learning**
   - Pan & Yang (2010). "A Survey on Transfer Learning"

---

**Research Team 작업 완료**
**담당자**: Research Agent
**작성일**: 2026-01-15
**상태**: ✅ Approved - Development Team 작업 시작 가능

---

**Sources**:
- [GitHub - NREL/BuildingsBench](https://github.com/NREL/BuildingsBench)
- [BuildingsBench Paper (arXiv)](https://arxiv.org/html/2307.00142v3)
- [NREL BuildingsBench Software](https://www.nrel.gov/research/software/buildingsbench--a-benchmark-for-universal-building-load-forecasting)

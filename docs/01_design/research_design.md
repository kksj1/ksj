# 🏗️ Design Team - Research Design Document

## 📌 연구 개요

**연구 제목**: Cross-Regional Generalization of Transformer-based Building Load Forecasting: A Comparative Study between US and Korean Building Data

**연구 목적**:
미국 건물 데이터로 사전 학습된 Transformer 모델을 고정한 상태에서, 미국과 한국 건물 데이터에 대한 예측 성능 차이를 통해 Cross-Regional Generalization 특성을 분석한다.

---

## 🎯 핵심 연구 질문 (Research Questions)

### RQ1: 데이터 지역 차이가 예측 성능에 미치는 영향
미국 건물 데이터로 학습된 Transformer 모델이 한국 건물 데이터에 적용될 때, 예측 오차는 어떻게 변화하는가?

### RQ2: 성능 차이의 원인 규명
한국 데이터에서 관찰되는 낮은 MAPE (약 13% vs 미국 19%)는 모델의 적응력인가, 아니면 데이터의 구조적 특성인가?

### RQ3: 일반화 가능성의 조건
Transformer 기반 부하 예측 모델의 Cross-Regional 일반화는 어떤 조건에서 성립하는가?

---

## 🧪 연구 설계 (Experimental Design)

### 실험 구조

```
┌─────────────────────────────────────────────────┐
│   Transformer Model (Pre-trained on US Data)   │
│                 [FIXED/FROZEN]                  │
└──────────────────┬──────────────────────────────┘
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
    ┌─────────┐         ┌─────────┐
    │ US Data │         │ KR Data │
    │  Input  │         │  Input  │
    └────┬────┘         └────┬────┘
         │                   │
         ▼                   ▼
    ┌─────────┐         ┌─────────┐
    │  MAPE   │         │  MAPE   │
    │  ~19%   │         │  ~13%   │
    └─────────┘         └─────────┘
```

### 핵심 설계 원칙

1. **모델 고정 (Model Freezing)**
   - 미국 데이터로 학습된 Transformer 가중치 고정
   - Fine-tuning 또는 재학습 금지
   - Zero-shot / Few-shot 방식 적용

2. **데이터만 변경 (Data Variation Only)**
   - 동일한 입력 형식 유지
   - 미국 건물 → 한국 건물로 입력 데이터만 교체
   - 전처리 파이프라인 통일

3. **공정한 비교 (Fair Comparison)**
   - 동일한 평가 지표 (MAPE, RMSE, MAE)
   - 동일한 예측 윈도우 (24시간 STLF)
   - 동일한 실험 환경

---

## 🔬 연구 가설 (Hypotheses)

### H1: 모델의 Cross-Regional 적용 가능성
**가설**: 미국 대규모 건물 데이터로 학습된 Transformer는 한국 건물 데이터에도 적용 가능하다.

**검증 방법**:
- 한국 데이터에서 MAPE < 20% 달성 여부
- 예측 패턴의 시각적 분석
- 시간대별 예측 정확도 분석

**예상 결과**:
한국 데이터에서도 MAPE 약 13%로 합리적인 예측 성능 확인

---

### H2: 성능 차이의 원인은 데이터 복잡도
**가설**: 한국 데이터에서 더 낮은 오차는 모델 적응이 아닌 데이터 구조적 단순성에 기인한다.

**검증 방법**:
- 데이터 분산(Variance) 비교
- 부하 패턴의 규칙성(Regularity) 분석
- 이상치(Outlier) 빈도 비교
- 계절성(Seasonality) 강도 비교

**예상 결과**:
- 한국 데이터: 더 규칙적이고 예측 가능한 패턴
- 미국 데이터: 더 다양하고 복잡한 부하 변동

---

### H3: 데이터 의존성 > 모델 능력
**가설**: Transformer 성능은 모델 자체보다 데이터 특성에 더 크게 의존한다.

**검증 방법**:
- 데이터 특성 지표와 MAPE 상관관계 분석
- Feature importance 분석
- 에러 패턴 분석 (시간대별, 계절별)

**예상 결과**:
데이터 복잡도 지표가 예측 오차를 설명하는 주요 변수로 확인

---

## ⚖️ 연구의 한계 및 범위 (Limitations & Scope)

### ✅ 본 연구의 범위

1. **Zero-shot Transfer Learning 연구**
   - 사전 학습된 모델의 일반화 능력 평가
   - Cross-Regional 적용 가능성 검증

2. **데이터 중심 분석**
   - 데이터 특성이 모델 성능에 미치는 영향
   - 지역별 건물 부하 패턴 비교

3. **Case Study 성격**
   - 미국-한국 2개 지역 비교
   - Transformer 단일 아키텍처 분석

### ⚠️ 본 연구의 한계

1. **모델 최적화 없음**
   - 한국 데이터에 대한 Fine-tuning 미실시
   - 하이퍼파라미터 튜닝 미실시
   - 따라서 "최적 성능"을 주장할 수 없음

2. **제한된 지역 범위**
   - 2개 국가(미국, 한국)로 제한
   - 다른 지역으로의 일반화는 추가 검증 필요

3. **단일 모델 아키텍처**
   - Transformer만 분석
   - LSTM, GRU 등 다른 모델과의 비교 부재

4. **데이터 규모 차이**
   - 미국 데이터 > 한국 데이터 (규모)
   - 샘플 크기 불균형 영향 가능

---

## 📊 예상 기여 (Expected Contributions)

### 학술적 기여

1. **Cross-Regional Generalization 실증 분석**
   - Transformer의 지역 간 전이 가능성 검증
   - Zero-shot 성능의 데이터 의존성 규명

2. **데이터 중심 AI 관점 제공**
   - 모델 성능에서 데이터 특성의 중요성 강조
   - 건물 부하 예측의 지역적 특성 분석

3. **BuildingsBench 확장 연구**
   - 원 논문의 미국 중심 벤치마크를 한국으로 확장
   - 국제 비교 연구의 기초 제공

### 실무적 기여

1. **사전 학습 모델의 실용성 검증**
   - 신규 지역 도입 시 재학습 필요성 판단 기준
   - 전이 학습 전략 수립 가이드

2. **데이터 품질 중요성 강조**
   - 예측 성능 향상을 위한 데이터 관리 지침
   - 지역별 데이터 특성 고려 필요성

---

## 🚫 금지 사항 (Prohibited Claims)

본 연구에서 **절대 주장하지 않을 내용**:

1. ❌ "Transformer가 한국 데이터에서 **더 우수하다**"
   - 이유: 모델 우월성이 아닌 데이터 단순성

2. ❌ "한국 건물이 미국 건물보다 **예측하기 쉽다**"
   - 이유: 데이터 샘플의 특성일 뿐, 국가 일반화 불가

3. ❌ "이 모델을 한국에 **그대로 적용 가능**"
   - 이유: 실무 적용은 Fine-tuning 및 검증 필요

4. ❌ "BuildingsBench 결과를 **재현**했다"
   - 이유: 재현이 아닌 확장 연구

---

## 📝 핵심 메시지 (Anchor Statement)

> **미국 건물 데이터로 학습된 Transformer 모델은 한국 건물 데이터에서도 낮은 예측 오차를 보였으나, 이는 모델의 우월성보다는 데이터 복잡도 차이에 따른 일반화 특성으로 해석되어야 한다.**

이 문장이 논문 전체를 관통하는 핵심 주장이다.

---

## 🔄 다음 단계 (Next Steps)

1. **Research Team**: BuildingsBench 논문 정밀 분석
2. **Development Team**: 실험 코드 설계 및 구현
3. **Validation Team**: 통계적 검증 방법론 수립
4. **Paper Writing Team**: 논문 구조 및 초안 작성

---

**Design Team 작업 완료**
**담당자**: Design Agent
**작성일**: 2026-01-15
**상태**: ✅ Approved - 다음 단계 진행 가능

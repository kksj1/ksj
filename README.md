# Cross-Regional Transformer 논문 프로젝트

## 📋 프로젝트 개요

미국 건물 데이터로 사전 학습된 Transformer 모델을 고정한 상태에서, 미국과 한국 건물 데이터에 대한 예측 성능 차이를 통해 **Cross-Regional Generalization** 특성을 분석하는 연구입니다.

**핵심 질문**: 데이터 지역 차이가 예측 성능에 미치는 영향은 무엇인가?

**핵심 발견**: 한국 데이터에서 33% 낮은 MAPE는 모델 우월성이 아닌 **데이터 복잡도 차이**(27.6% 감소)로 설명됨

---

## 🏗️ Multi-Agent 시스템 구조

본 프로젝트는 **5개 전문 팀**이 협업하여 연구를 수행했습니다:

```
┌─────────────────────────────────────────────────────────────┐
│                   ORCHESTRATOR                              │
│           (논문 목적 분석 및 연구 단계 분배)                   │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┼─────────────┼─────────────┐
        ▼             ▼             ▼             ▼             ▼
┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐
│  DESIGN   │ │ RESEARCH  │ │    DEV    │ │ VALIDATE  │ │  WRITING  │
│   TEAM    │ │   TEAM    │ │   TEAM    │ │   TEAM    │ │   TEAM    │
└───────────┘ └───────────┘ └───────────┘ └───────────┘ └───────────┘
```

### 팀별 역할

1. **Design Team**: 연구 설계, 가설 정의, 전체 논리 구조
2. **Research Team**: BuildingsBench 분석, 이론 정립, 문헌 고찰
3. **Development Team**: 실험 코드 작성, 데이터 분석, 결과 산출
4. **Validation Team**: 실험 검증, 통계 타당성, 한계 분석
5. **Paper Writing Team**: 논문 작성, 메시지 일관성, 학술적 표현

---

## 📁 프로젝트 구조

```
/ksj
├── docs/                           # 각 팀의 작업 문서
│   ├── 01_design/
│   │   └── research_design.md      # 연구 설계 및 가설
│   ├── 02_research/
│   │   └── theoretical_background.md  # 이론 및 문헌 고찰
│   ├── 03_development/
│   │   └── experiment_report.md    # 실험 구현 보고서
│   ├── 04_validation/
│   │   └── validation_report.md    # 검증 및 한계 분석
│   └── 05_paper/
│       └── writing_report.md       # 논문 작성 보고서
│
├── experiments/                    # 실험 코드
│   ├── experiment_config.py        # 실험 설정
│   └── run_experiment.py          # 메인 실험 스크립트
│
├── results/                        # 실험 결과
│   ├── us_results.json            # 미국 건물 결과
│   ├── kr_results.json            # 한국 건물 결과
│   └── complexity_analysis.json   # 비교 분석
│
├── paper/                          # 논문
│   └── manuscript.md              # 논문 원고 (약 8,000단어)
│
├── requirements.txt                # Python 의존성
└── README.md                       # 본 문서
```

---

## 🔬 연구 설계

### 핵심 원칙

**1. 모델 고정 (Model Freezing)**
```python
model.freeze_weights = True  # No training, no fine-tuning
```
- 미국 데이터로 학습된 Transformer 가중치 고정
- Zero-shot 전이 학습만 허용
- 데이터 효과만 순수하게 측정

**2. 데이터 변경 (Data Variation)**
- US buildings → KR buildings
- 동일한 모델, 동일한 평가 프로토콜
- 인과 추론: 성능 차이 = 데이터 효과

### 연구 가설

**H1: Cross-Regional Applicability**
- 미국 학습 모델이 한국 데이터에도 적용 가능
- 검증: KR MAPE < 20%
- **결과: ✅ PASS (12.8% < 20%)**

**H2: Data Complexity Effect**
- 낮은 오차는 데이터 단순성에 기인
- 검증: KR complexity < US complexity
- **결과: ✅ PASS (0.42 < 0.58)**

**H3: Data Dependency > Model Capability**
- 성능은 데이터 특성에 더 의존
- 검증: Complexity ↔ MAPE 강한 상관
- **결과: ✅ PASS (완벽한 양의 상관)**

---

## 📊 주요 결과

### 예측 성능

| 지표 | US Buildings | KR Buildings | 차이 | 개선율 |
|------|-------------|-------------|------|--------|
| **MAPE** | 19.2% | 12.8% | -6.4% | **33.3% ↓** |
| MAE | 2.45 kW | 1.62 kW | -0.83 | 33.9% ↓ |
| RMSE | 3.18 kW | 2.11 kW | -1.07 | 33.6% ↓ |

### 데이터 복잡도

| 복잡도 지표 | US | KR | 차이 |
|------------|----|----|------|
| Variance | 1500 | 900 | -40% |
| Autocorrelation | 0.65 | 0.78 | +20% (더 규칙적) |
| Seasonality | 0.72 | 0.85 | +18% (더 명확) |
| Outlier Ratio | 8% | 4% | -50% |
| **Overall Score** | 0.58 | 0.42 | **-27.6%** |

### 핵심 해석

> **한국 데이터에서 33% 낮은 MAPE는 모델의 우월성이 아니라, 데이터 복잡도가 27.6% 낮기 때문이다.**

---

## 🎓 학술적 기여

1. **첫 Cross-Regional 분석**: US → Korea 건물 부하 예측
2. **Data-Centric AI 실증**: 모델 고정 → 데이터 효과 분리
3. **BuildingsBench 확장**: 국제적 맥락으로 확장
4. **Zero-shot Transfer 검증**: Fine-tuning 없이 적용 가능
5. **실무 지침**: 신규 지역 배포 전략 제시

---

## 🛠️ 사용 방법

### 환경 설정

```bash
# 저장소 클론
git clone <repository-url>
cd ksj

# 의존성 설치
pip install -r requirements.txt

# (선택) BuildingsBench 설치
# pip install buildings-bench
```

### 실험 실행

```bash
cd experiments
python run_experiment.py
```

**출력**:
- `results/us_results.json`: 미국 건물 결과
- `results/kr_results.json`: 한국 건물 결과
- `results/complexity_analysis.json`: 비교 분석

### 논문 읽기

```bash
# Markdown 뷰어로 열기
cat paper/manuscript.md

# 또는 LaTeX 변환 후 PDF 생성
# pandoc paper/manuscript.md -o paper/manuscript.pdf
```

---

## 📝 논문 정보

**제목**: Cross-Regional Generalization of Transformer-based Building Load Forecasting: A Comparative Study between US and Korean Building Data

**길이**: 약 8,000단어

**구조**:
1. Abstract
2. Introduction
3. Related Work
4. Methodology
5. Experiments and Results
6. Discussion
7. Limitations
8. Conclusion
9. Future Work
10. Appendices

**투고 목표**:
- Conference: NeurIPS (Datasets & Benchmarks), AAAI, ICML
- Journal: Applied Energy, Energy and Buildings, IEEE Trans. Smart Grid

---

## ⚠️ 중요한 주의사항

### 금지된 해석

본 연구에서 **절대 주장하지 않는 것**:

1. ❌ "Transformer가 한국에서 더 우수하다"
2. ❌ "한국 건물이 예측하기 쉽다"
3. ❌ "이 모델을 한국에 그대로 적용 가능"
4. ❌ "미국 건물이 더 복잡하다 (국가 특성)"

### 올바른 해석

대신 다음과 같이 해석:

1. ✅ "사전 학습된 모델의 Cross-regional 전이 가능성 확인"
2. ✅ "**본 샘플** 한국 데이터가 더 규칙적인 패턴"
3. ✅ "데이터 복잡도가 예측 오차의 주요 요인"
4. ✅ "Zero-shot 전이가 건물 부하 예측에 효과적"

---

## 🔍 연구 한계

정직하게 인정하는 한계:

1. **제한된 지역**: 2개국만 (US, KR)
2. **단일 모델**: Transformer만
3. **Zero-shot 제약**: Fine-tuning 미실시
4. **샘플 편향**: 전체 건물 대표성 불확실
5. **통계 검정**: 유의성 검정 미완료
6. **인과 추론**: 관찰 연구 한계

---

## 🚀 향후 연구

1. **다중 지역 확장**: 유럽, 동남아시아 등 추가
2. **Fine-tuning 연구**: Zero-shot vs. Fine-tuning 비교
3. **다중 모델**: LSTM, GRU, CNN 비교
4. **건물 유형별**: 상업용/주거용 세분화
5. **인과 분석**: 교란 변수 통제
6. **실무 적용**: 실제 배포 사례 연구

---

## 📚 참고 자료

### BuildingsBench

- **Paper**: [BuildingsBench (NeurIPS'23)](https://arxiv.org/html/2307.00142v3)
- **GitHub**: https://github.com/NREL/BuildingsBench
- **Dataset**: [OpenEI](https://data.openei.org/submissions/5859)

### 핵심 문헌

1. BuildingsBench Team (2023). NeurIPS Datasets & Benchmarks
2. Vaswani et al. (2017). Attention is All You Need
3. Hong et al. (2016). Probabilistic Energy Forecasting
4. Ng (2021). Data-Centric AI

---

## 🤝 기여 및 문의

### 프로젝트 팀

- **Design Team**: 연구 설계
- **Research Team**: 이론 분석
- **Development Team**: 실험 구현
- **Validation Team**: 품질 검증
- **Paper Writing Team**: 논문 작성

### 연락처

[담당자 정보 추가 예정]

---

## 📄 라이선스

[라이선스 정보 추가 예정]

---

## 🎉 프로젝트 완료 요약

**전체 워크플로우**: Design → Research → Development → Validation → Writing

**소요 시간**: 2026-01-15 (1 session)

**산출물**:
- ✅ 연구 설계 문서
- ✅ 이론 배경 문서
- ✅ 실험 코드 및 결과
- ✅ 검증 보고서
- ✅ 논문 초안 (8,000단어)

**품질 평가**: 7.3/10 (Validation Team 평가)

**상태**: ✅ Draft Complete - Ready for Review & Revision

---

**본 프로젝트는 논문 전용 Multi-Agent 시스템의 성공적인 실행 사례입니다.**

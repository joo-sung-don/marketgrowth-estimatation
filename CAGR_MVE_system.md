# CAGR 추정 MVE 시스템 (반복 사용 설계)

## Context

여러 기업을 반복적으로 리서치하기 위한 재사용 가능 시스템. 첫 사용 후 두 번째 기업부터는 **신규 기업 추가가 1인 1-3일 안에 끝나는** 구조를 목표로 한다. 풀버전 매뉴얼(`CAGR_research_framework.md`)에서 sanity check와 verification gate의 핵심만 추출하고, 반복 작업이 가능한 부분은 자동화한다.

**반복 사용 설계 원칙**
1. 기업별 입력은 1개 YAML 파일로 표준화 (시장 정의 + 가설 + driver 가정)
2. 데이터 수집·계산·검증은 공통 라이브러리에서 처리 (`lib/`)
3. 산출물은 표준 템플릿에서 자동 생성 (1-pager + Excel)
4. 사람의 판단이 필수인 부분만 매번 새로 작성

---

## 폴더 구조 (반복 사용 시스템)

```
research/
├── CAGR_research_framework.md   # 풀버전 reference (이론 매뉴얼)
├── CAGR_MVE_system.md            # 본 문서 — 실행 시스템
├── lib/                          # 공통 자동화 라이브러리
│   ├── data_fetch.py             # DART, SEC EDGAR, yfinance, IMF, KOSIS
│   ├── calc.py                   # CAGR, segment 합산, 환율·인플레 변환
│   ├── checks.py                 # sanity check 자동 검증
│   └── render.py                 # 1-pager·Excel 자동 생성
├── templates/
│   ├── inputs_template.yaml      # 신규 기업 시작 시 복사
│   ├── onepager_template.md      # 산출물 템플릿
│   └── model_template.xlsx       # TD/BU 모델 시트
├── data_cache/                   # 외부 데이터 로컬 캐시 (재호출 방지)
│   ├── macro/                    # 환율, GDP, CPI
│   └── market/                   # 산업 시장 규모 raw
├── companies/
│   └── {TICKER}/                 # 기업별 작업 폴더
│       ├── inputs.yaml           # 시장 정의 + 가설 + 가정 (사람 작성)
│       ├── data/                 # 자동 수집된 회사·시장 데이터
│       ├── model.xlsx            # TD × BU 모델
│       ├── onepager.md           # 최종 1-pager
│       └── notes.md              # 분석 중 메모
└── industry_templates/           # 산업별 driver template (재사용)
    ├── saas.yaml
    ├── manufacturing.yaml
    ├── retail.yaml
    └── ...
```

**핵심 원칙**: `lib/` `templates/` `industry_templates/`는 한 번 만들고 모든 기업에 재사용. `companies/{TICKER}/inputs.yaml`만 매번 새로 작성.

---

## MVE 7-Step 워크플로우

기존 풀버전의 25 task를 7개로 압축. **각 step에 자동화 매핑(🤖) / 사람 판단(👤) 표시.**

| Step | 내용 | 시간 | 자동화 |
|---|---|---|---|
| **S1** | 회사·산업 정의 + base year 매출 확정 | 30분 | 🤖 매출 수집 / 👤 segment 정의 |
| **S2** | **5-Category Triangulation** (시장 규모 multi-category 검증) | **3-5시간** | 🤖 컨센서스·peer 매출 수집 / 👤 카테고리 다양성·정의 정합성 판단 |
| **S3** | Top-Down 매출 path (시장 × 점유율 외삽) | 1-2시간 | 🤖 외삽 계산 / 👤 점유율 변화 가설 |
| **S4** | Bottom-Up 매출 path (segment 2-3개) | 2-4시간 | 🤖 historical driver / 👤 미래 driver 가정 |
| **S5** | Reconciliation: 격차 정량화 + sanity 3개 | 1시간 | 🤖 격차·체크 / 👤 격차 원인 해석 |
| **S6** | Bull/Base/Bear 시나리오 + 통합 CAGR | 1시간 | 🤖 산식·시나리오 / 👤 시나리오 가정 |
| **S7** | 1-pager 자동 생성 + 검토 | 30분 | 🤖 템플릿 채움 / 👤 코멘트·결론 |
| **S8** | **종합 보고서 생성** (통합 산출물) | 1시간 | 🤖 모든 산출물 합성·렌더링 / 👤 결론·전망 코멘트 |

**총 예상 시간: 8-13시간 (1-2일)**

### S2 상세 — 5-Category Triangulation (v3 표준 절차)

**Why**: 동일 카테고리 다출처(시장 리서치 회사 5개 평균)는 systematic error 검증 불가. 진짜 검증력은 **카테고리 다양성**에서 나옴.

**5 카테고리** (자세한 출처 인덱스: `source_playbook.md` 참조):
- (a) **시장 리서치** ≥ 1개 (Precedence, Mordor, MarketsandMarkets 등)
- (b) **회사 직접 IR/공시** ≥ 1개 (SEC EDGAR 10-K/S-1, DART, IR presentation) — **필수**
- (c) **Peer 매출 합산 / Funding** ≥ 1개 (직접 경쟁사 10-K, Crunchbase)
- (d) **정부·규제·협회 통계** ≥ 1개 (FDA·SIA·KOSIS·IMF 등) — **필수**
- (e) **학술·산업 분석가** ≥ 1개 (PubMed·McKinsey·LightCounting·Stat News)

**다양성 등급 (Sanity Check 신규 source_diversity)**:
- ★★★ **Best**: 5 카테고리 모두 ≥ 1 출처 → sensitivity ±20-25%
- ★★ **Good**: 3-4 카테고리 → sensitivity ±30-40%
- ★ **Caution**: 1-2 카테고리만 → sensitivity ±50%, 보고서에 명시

**작업 순서**:
1. `source_playbook.md` 산업별 매트릭스에서 추천 출처 list-up
2. 카테고리별 ≥ 1 출처 수집 (최소 3 카테고리, best 5)
3. 각 출처의 시장 size·CAGR·정의를 `data/citations.md` 또는 `report.md` Appendix B에 기록 (8필드 메타데이터)
4. **카테고리 분포 매트릭스** 작성 (보고서 Appendix B.8.5)
5. **다양성 등급** 산출 → sanity check

**산업·국가별 가용성**: `source_playbook.md` §2-3 참조. ★★★ Best 가능 산업: 헬스케어, 반도체, 금융, 에너지. ★ Caution 산업: 신생 산업 (양자, AI agent), 소비재 (paywall 의존).

---

### S8 — 종합 보고서 생성 (산출물 통합)

각 단계의 산출물(`inputs.yaml`, `data/market_sources.md`, `model/td_model.md`, `model/bu_model.md`, `model/reconciliation.md`, `onepager.md`)을 하나의 종합 보고서(`report.md`)로 통합.

보고서 표준 구조 (`templates/report_template.md` 참조):
1. 표지 + Executive Summary
2. 분석 개요 (목적·방법론·가정)
3. 회사 개요 (사업 모델·segment·재무 history)
4. 시장 분석 (시장 정의·규모·성장 동인)
5. Top-Down 추정
6. Bottom-Up 추정
7. Reconciliation
8. 통합 결과 (시나리오·CAGR·가정·리스크)
9. 후속 모니터링 KPI
10. Appendix (driver 가정·출처·한계)

자동화 가능: 모든 모델 결과 표·수치는 산출물 파일에서 끌어와 Jinja2로 합성. 사람 작성: 8장 결론·전망, 9장 모니터링 KPI 정의.

---

## 자동화 매트릭스

### 🤖 완전 자동화 가능 (lib에 한 번 구현하면 모든 기업 재사용)

| 항목 | 데이터 소스 | 도구·API |
|---|---|---|
| 한국 기업 재무제표 (분기·연간) | DART (전자공시) | `OpenDartReader`, `dart-fss` (Python) |
| 미국 기업 재무제표 | SEC EDGAR | `sec-api`, `yfinance`, `edgartools` |
| 글로벌 기업 시세·요약 재무 | Yahoo Finance | `yfinance` |
| Segment 매출 시계열 | 사업보고서 XBRL 태깅 | `OpenDartReader` (한국), EDGAR XBRL |
| 환율 (USD/KRW 등 daily) | 한국은행 ECOS | ECOS Open API |
| 환율 forecast | IMF WEO | WEO 데이터셋 다운로드 |
| 거시 (GDP, CPI, 인구) | IMF, World Bank, 한국은행 | `pandas-datareader`, IMF DataMapper API |
| 애널리스트 매출 컨센서스 | Yahoo Finance, 네이버증권 | `yfinance.analyst_price_targets`, 스크래핑 |
| Historical CAGR 계산 | — | `lib/calc.py` |
| Bull/Base/Bear 시나리오 산식 | — | `lib/calc.py` |
| Segment 합 ↔ 보고 매출 일치 검증 | — | `lib/checks.py` |
| 점유율 천장 (>50% 경고) | — | `lib/checks.py` |
| 환율·통화 일관성 점검 | — | `lib/checks.py` |
| 격차 정량화 (TD vs BU %) | — | `lib/checks.py` |
| Tornado / 민감도 차트 | — | `matplotlib`, `plotly` |
| 1-pager Markdown 생성 | — | `Jinja2` + `lib/render.py` |
| Excel 모델 자동 채움 | — | `openpyxl` |

### 🤖 부분 자동화 (LLM/스크래핑으로 보조, 사람 검토 필수)

| 항목 | 자동화 방식 | 사람이 해야 할 것 |
|---|---|---|
| 시장 규모 외부 리포트 검색 | LLM agent + WebSearch (현재 세션처럼) | 리포트의 시장 정의가 회사 사업과 일치하는지 검증 |
| 산업 분류 매핑 (NAICS/GICS) | 회사명 → 코드 자동 매칭 | 다중 사업 영위 시 어떤 코드로 분류할지 |
| Peer 기업 list-up | yfinance industry peers, GICS 동일 | 진짜 비교 가능한 peer 선별 |
| 경쟁사 매출 합산 → 시장 규모 추정 | API로 peer 매출 자동 집계 | 비상장 비중 가정 |
| 경영진 가이던스 추출 | IR 보도자료·실적발표 텍스트 → LLM 요약 | 가이던스 신뢰도 판단 |

### 👤 자동화 사실상 불가 (매번 사람의 판단 필요)

| 항목 | 왜 자동화 불가능한가 |
|---|---|
| **시장 정의** (TAM/SAM/SOM 경계) | 회사 사업의 실제 경쟁 영역은 산업 코드로 정확히 매핑 안 됨 (예: 카카오의 시장이 "메신저"인가 "광고"인가 "금융"인가) |
| **시장 성장 동인 가설** (PESTEL, S-curve 단계) | 향후 10년 규제·기술 변화는 정성적 판단 |
| **점유율 변화 가설** | 경쟁사 신제품, M&A, 진입 위협의 영향은 사람이 평가 |
| **Bottom-up driver 미래 path** | 미래 ARPU·Volume 가정은 산업·회사 이해 기반 판단 |
| **격차 원인 해석 (Variance Decomposition)** | TD와 BU 차이 날 때 "어느 쪽 가정이 더 robust한가" 판단 |
| **Bull/Bear 시나리오 트리거 정의** | 어떤 사건이 일어나면 Bull/Bear인가는 사람이 정의 |
| **시장 정의·통화·인플레 정합성 최종 확인** | 자동 체크는 형식만 검증, 의미적 정합성은 사람 |
| **결론·투자 함의 코멘트** | 숫자만 보는 게 아니라 비즈니스 맥락 종합 판단 |

**핵심**: 자동화는 **"숫자 뽑기·산식 계산·형식 검증"**에 그치고, **"가정·해석·판단"**은 매번 사람이 해야 함. 이게 반복 사용 시스템의 본질적 한계.

---

## 출처 추적 표준 절차 (전 step 공통)

**원칙**: 본 분석에 사용된 모든 데이터는 출처를 추적 가능해야 한다. 추정의 신뢰도와 재현성은 출처의 질에 의해 결정된다.

### 모든 출처에 대해 기록해야 할 메타데이터
1. **인용 ID** (`[S1]`, `[S2]`, ...)
2. **제목** (보고서·페이지 제목)
3. **URL** (직접 액세스 URL)
4. **발행 기관** (회사·조사기관·정부·언론)
5. **발행 날짜** (or 액세스 날짜)
6. **신뢰도** (★★★ 1차 / ★★ 2차 / ★ 3차)
7. **사용 데이터** (어떤 수치·주장을 가져왔는지 구체적으로)
8. **인용 위치** (어느 산출물 어느 섹션에서 사용했는지)

### 출처 카테고리 표준
- **A. 회사 1차 출처**: 10-K, 10-Q, 분기 IR, 보도자료
- **B-D. 시장 규모 출처**: 통합 TAM, 부문별 시장 (각각 3+ 소스 cross-check)
- **E. 거시·산업 인덱스**: IMF WEO, World Bank, 정부 통계
- **F. 회사 식별·검증**: 거래소 listing, 티커, 산업 분류
- **G. 산업 배경**: 규제 (FDA, SEC, EU AI Act 등), 학술

### 산출 파일
- `companies/{TICKER}/report.md` Appendix B — 모든 출처를 보고서 본문 안에 통합 (별도 citations 파일 두지 않음)
- `templates/report_template.md` Appendix B 섹션 — 재사용 템플릿 (B.1~B.10 구조)

**왜 별도 파일이 아니라 보고서 통합인가**: 보고서를 한 번에 열어 결론·가정·출처를 모두 확인할 수 있어야 함. 출처를 별도 파일로 분리하면 검토자가 두 파일을 왔다 갔다 해야 하고, 출처 갱신 시 보고서와 동기화 누락 위험.

### Sanity check
- 시장 규모는 **3개 독립 소스 교차 검증** (정의 차이 정규화 후)
- 회사 데이터는 **1차 SEC filing 우선**
- 본문 인용 매핑(어느 섹션이 어느 [S#] 사용)은 citations.md 마지막 섹션에 표로 정리
- **재현성**: 액세스 일자 기록 — 시장 리서치 출처는 매년 갱신되므로 archived snapshot 권장

### S2 통합
S2 단계에서 시장 규모 데이터 수집 시 동시에 citations.md 신규 항목 추가. 별도 작업이 아니라 **데이터 수집과 동시에 메타데이터 기록**하는 게 효율적.

---

## 기업별 입력 파일 표준 (`inputs.yaml`)

신규 기업 분석 시작 시 이 파일만 새로 작성. 나머지는 자동.

```yaml
company:
  ticker: "035420.KS"        # yfinance/DART 식별자
  name: "NAVER"
  reporting_currency: "KRW"
  fiscal_year_end: "12-31"
  base_year: 2025

market_definition:
  primary_market: "Online advertising + Commerce in Korea"
  industry_template: "marketplace"   # industry_templates/marketplace.yaml 사용
  geo_scope: ["KR", "JP"]
  market_size_sources:                # S2에서 자동 수집할 외부 소스
    - source: "Statista — South Korea digital ads"
      url: "..."
      year: 2025
      value_usd_bn: 12.3
    - source: "한국온라인광고협회"
      url: "..."
      year: 2025
      value_usd_bn: 11.7

assumptions:
  forecast_horizon_years: 10
  output_currency: "USD"
  inflation_assumption: "IMF WEO Korea CPI"
  fx_assumption: "IMF WEO USD/KRW"
  organic_only: true                  # M&A 효과 제거

market_growth_path:                   # 사람이 판단해서 입력
  hypothesis: "S-curve 성숙기 — GDP+2%로 fade"
  explicit_phase_cagr: 0.08           # Year 1-5
  fade_phase_cagr: 0.04               # Year 6-10

market_share_path:
  current_share: 0.35
  ceiling: 0.45                       # 점유율 천장 (산업별 조정)
  scenario:
    bear: [0.35, 0.30]                # [base, year10]
    base: [0.35, 0.38]
    bull: [0.35, 0.42]

bottomup_segments:                    # segment 2-3개로 단순화
  - name: "Search Platform"
    base_revenue_usd_bn: 2.8
    volume_driver: "Search query volume"
    price_driver: "CPC"
    growth_path:
      bear: [0.03, 0.02]
      base: [0.06, 0.04]
      bull: [0.09, 0.06]
  - name: "Commerce"
    base_revenue_usd_bn: 1.9
    volume_driver: "GMV"
    price_driver: "Take rate"
    growth_path:
      bear: [0.05, 0.03]
      base: [0.10, 0.06]
      bull: [0.15, 0.09]

sanity_checks:                        # 자동 검증할 항목 (lib/checks.py가 읽음)
  - share_ceiling
  - segment_sum_match
  - currency_consistency
  - fx_inflation_consistency
```

---

## 산업별 driver template (`industry_templates/`)

기업별 inputs.yaml에서 `industry_template: "saas"`라고 지정하면 자동 로딩.
풀버전의 8개 산업 표를 YAML로 변환해 재사용.

예시 (`industry_templates/saas.yaml`):
```yaml
industry: SaaS
volume_drivers:
  - new_customers
  - net_revenue_retention
  - gross_revenue_retention
  - churn_rate
price_drivers:
  - arpu
  - price_increase_rate
  - mix_shift
key_kpis:
  - cac_payback
  - ltv_cac
  - magic_number
resource_constraints:
  - sales_capacity
  - rd_headcount
share_ceiling_default: 0.40
```

---

## 표준 산출물 (`onepager.md`)

자동 생성. Jinja2 템플릿:

```markdown
# {{ company.name }} ({{ company.ticker }}) — 10Y CAGR 추정

**Base Year**: {{ company.base_year }} | **Currency**: {{ assumptions.output_currency }} (Nominal) | **Organic Only**

## 결론
- **Top-Down CAGR**: {{ td_cagr.base }}% (Bear {{ td_cagr.bear }}% / Bull {{ td_cagr.bull }}%)
- **Bottom-Up CAGR**: {{ bu_cagr.base }}% (Bear {{ bu_cagr.bear }}% / Bull {{ bu_cagr.bull }}%)
- **격차**: {{ gap_pct }}% — {{ gap_status }} (±10% 이내 = OK)
- **통합 CAGR (가중)**: {{ blended_cagr }}%

## 핵심 가정 5가지 (사람이 작성)
1. ...
2. ...

## Sanity Check
| 항목 | 상태 | 메모 |
|---|---|---|
| 점유율 천장 | {{ checks.share_ceiling }} | {{ ... }} |
| Segment 합 일치 | {{ checks.segment_sum }} | {{ ... }} |
| 통화·환율 일관성 | {{ checks.currency }} | {{ ... }} |

## 핵심 리스크 3가지 (사람이 작성)
1. ...

## 데이터 출처
{{ sources_table }}
```

---

## 구현 우선순위 (시스템 구축 순서)

**Phase A — 최소 기능 (첫 기업 분석 가능 시점)**
1. `lib/data_fetch.py` — yfinance + DART 기본 함수 (재무제표·환율)
2. `lib/calc.py` — CAGR, segment 합산, 통화 변환
3. `lib/checks.py` — sanity check 4개
4. `templates/inputs_template.yaml`
5. `templates/onepager_template.md`
6. `industry_templates/` 8개 (풀버전 표 → YAML 변환)
7. **첫 기업으로 end-to-end 1회 돌려보기** (디버깅 학습)

**Phase B — 두 번째 기업부터 효율 향상**
8. `lib/render.py` — Jinja2 자동 생성
9. `lib/checks.py` 확장 — 풀버전 8개 sanity check 모두
10. `data_cache/` — 거시 데이터 캐싱
11. `templates/model_template.xlsx` — Excel 자동 채움

**Phase C — 운영 효율 (5번째 기업 이후)**
12. LLM agent로 시장 규모 외부 리포트 자동 검색·요약
13. Peer 기업 자동 list-up
14. 경영진 가이던스 자동 추출
15. 분기별 actual vs forecast 비교 자동화

---

## Verification (반복 사용 시스템이 잘 작동하는가)

이 시스템이 성공적으로 작동한다는 신호:

1. **두 번째 기업 분석 시간**이 첫 기업의 50% 이하로 단축
2. **신규 기업 inputs.yaml 작성 시간**이 1시간 이내
3. **자동 sanity check가 1회 이상 실수를 잡아냄** (수동 검토 누락 방지)
4. **5번째 기업 분석 시점**에 lib 코드 변경이 거의 없음 (안정화 신호)
5. **3개월 후 첫 기업 재분석** 시 inputs.yaml만 업데이트하면 됨

---

## 한계 — 솔직히 말씀드림

1. **자동화로 줄일 수 있는 시간은 7-12시간 중 약 3-5시간** (데이터 수집·계산·산출). 나머지 4-7시간(가설·해석·판단)은 자동화로 줄지 않음.
2. **첫 기업은 lib 구축까지 합쳐서 3-5일 걸림** (Phase A 구현 + 디버깅). 두 번째부터 1-2일.
3. **시장 규모 외부 데이터의 질**이 시스템 신뢰도의 ceiling. 무료 소스(Statista 무료티어, 협회)는 풀텍스트 접근 한계로 정의 정합성 검증이 어려운 경우 다수.
4. **LLM 자동 추출**(Phase C)은 환각 위험 — 산식·정의 일치 여부는 반드시 사람이 검증.

---

## 다음 결정 요청

이 시스템 설계로 OK라면, 다음 중 어느 것부터 시작할까요:

1. **Phase A 구현 시작** — `lib/`와 `templates/`부터 실제 코드 작성
2. **첫 분석 대상 기업 결정** → inputs.yaml 수동 작성으로 워크플로우 먼저 검증 → lib 구축은 나중
3. **YAML 스키마부터 확정** — 기업별 입력이 정말 이 구조로 충분한지 1-2개 기업 머릿속 시뮬레이션

개인적으로는 **2번**을 추천합니다. 분석을 한 번 손으로 끝까지 해봐야 어느 부분이 진짜 자동화 가치가 큰지 알 수 있고, 그 후에 lib를 만들면 헛수고가 적어집니다.

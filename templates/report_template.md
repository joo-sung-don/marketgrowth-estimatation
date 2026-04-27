# {{ company.name }} ({{ company.exchange }}: {{ company.ticker }})
## 10년 매출 CAGR 추정 종합 보고서

| 항목 | 내용 |
|---|---|
| Base Year | {{ company.base_year }} (organic) |
| Forecast Horizon | {{ assumptions.horizon }}년 ({{ company.base_year + 1 }}-{{ company.base_year + assumptions.horizon }}) |
| Currency | {{ assumptions.currency }} ({{ assumptions.price_basis }}) |
| M&A 처리 | {{ "유기적 성장만" if assumptions.organic_only else "M&A 포함" }} |
| 작성일 | {{ report_date }} |
| 산업 분류 | {{ company.industry_template }} |

---

## Executive Summary

**결론**: {{ company.name }}의 {{ assumptions.horizon }}년 매출 CAGR Base case **{{ blended.base_cagr }}%** ({{ company.base_year }} ${{ base_revenue }}M → {{ company.base_year + assumptions.horizon }} ${{ base_revenue_2035 }}M).

| 시나리오 | {{ company.base_year + assumptions.horizon }} Revenue | Blended CAGR | TD CAGR | BU CAGR |
|---|---|---|---|---|
| Bear | ${{ scenario.bear_2035 }} | **{{ blended.bear_cagr }}%** | {{ td.bear_cagr }}% | {{ bu.bear_cagr }}% |
| **Base** | **${{ scenario.base_2035 }}** | **{{ blended.base_cagr }}%** | {{ td.base_cagr }}% | {{ bu.base_cagr }}% |
| Bull | ${{ scenario.bull_2035 }} | **{{ blended.bull_cagr }}%** | {{ td.bull_cagr }}% | {{ bu.bull_cagr }}% |

**핵심 메시지** (사람 작성):
- ...
- ...
- ...

---

## 1. 분석 개요

### 1.1 분석 목적
{{ purpose }}

### 1.2 방법론
Top-Down × Bottom-Up triangulation 방식. 두 독립 추정 경로를 산출 후 격차를 변수별로 분해해 신뢰도 가중 통합.

### 1.3 핵심 가정
{% for a in key_assumptions %}- {{ a }}
{% endfor %}

---

## 2. 회사 개요

### 2.1 사업 모델
{{ company.description }}

### 2.2 Segment 구조
| Segment | {{ company.base_year }} Revenue (organic) | 비중 |
|---|---|---|
{% for s in segments %}| {{ s.name }} | ${{ s.base_revenue }}M | {{ s.share }}% |
{% endfor %}

### 2.3 최근 실적 요약
{{ recent_performance_summary }}

---

## 3. 시장 분석

### 3.1 시장 정의
{{ market_definition }}

### 3.2 시장 규모
| 시장 | {{ company.base_year }} Size | CAGR | {{ company.base_year + assumptions.horizon }} Size |
|---|---|---|---|
{% for m in markets %}| {{ m.name }} | ${{ m.base_size }}B | {{ m.cagr }}% | ${{ m.end_size }}B |
{% endfor %}

### 3.3 성장 동인
{{ growth_drivers_analysis }}

### 3.4 Multi-Category Cross-Validation (v3 표준 의무)

5-Category triangulation으로 시장 size 가정의 robustness 검증. 자세한 5-Category 정의·산업별 추천 출처는 `source_playbook.md` 참조.

| 카테고리 | 출처 | 시장/매출 추정 | 본 분석 평가 |
|---|---|---|---|
| (a) 시장 리서치 | [S#] | $X.XB | base 가정 |
| (b) 회사 IR | [S#] | $X.XB (회사 자체 TAM) | 검증 |
| (c) Peer 매출 합산 | [S#] | $X.XB (상장 peer 합) | 검증 |
| (d) 정부·규제·협회 | [S#] | 정성/정량 | 검증 |
| (e) 학술·산업 분석가 | [S#] | 정의 cross-check | 검증 |

**검증 결과**:
- 본 분석의 핵심 가정 (예: addressable subset 비중 X%)이 4개 추가 카테고리 출처와 broad consistency 확인 여부
- ⚠ 카테고리 간 격차 큰 항목 명시
- 다양성 등급 산출: ★★★ Best (5 카테고리) / ★★ Good (3-4) / ★ Caution (1-2)

**작성 가이드**: TEM v2.1 §4.2 Step 6 또는 POET §4.X Multi-Category Cross-Validation 섹션을 참조 양식으로 사용.

---

## 4. Top-Down 추정

### 4.1 Approach (a) — 통합 TAM × 점유율
{{ td_approach_a_table_and_results }}

### 4.2 Approach (b) — 부문별 시장 × 부문별 점유율
{{ td_approach_b_table_and_results }}

### 4.3 TD 결과 비교 및 채택
{{ td_comparison_and_selection }}

---

## 5. Bottom-Up 추정

### 5.1 Segment별 Driver 분해
{% for seg in bu_segments %}
#### {{ seg.name }}
{{ seg.driver_breakdown }}
{% endfor %}

### 5.2 자원 제약 점검
{{ resource_constraints_check }}

### 5.3 BU 합계
{{ bu_total_table }}

---

## 6. Reconciliation

### 6.1 격차 정량화
{{ gap_quantification }}

### 6.2 격차의 변수별 분해
{{ variance_decomposition }}

### 6.3 Sanity Check
{{ sanity_check_results }}

---

## 7. 통합 결과

### 7.1 시나리오별 매출 path
{{ scenario_revenue_path }}

### 7.2 통합 CAGR (가중 산출)
{{ blended_cagr_calculation }}

### 7.3 핵심 가정 5가지
{% for a in key_assumptions_top5 %}{{ loop.index }}. {{ a }}
{% endfor %}

### 7.4 핵심 리스크 3가지
{% for r in key_risks_top3 %}{{ loop.index }}. {{ r }}
{% endfor %}

---

## 8. 결론 및 전망 (사람 작성)
{{ conclusion_and_outlook }}

---

## 9. 후속 모니터링 KPI

분기별 actual vs forecast 비교 시 추적할 변수:
{% for kpi in monitoring_kpis %}- {{ kpi.name }}: {{ kpi.threshold }} 변화 시 추정 재구축 트리거
{% endfor %}

---

## Appendix

### A. Driver 가정 상세
참조: `inputs.yaml`, `model/bu_model.md`

### B. 데이터 출처 인용 명세 (전체)

**액세스 일자**: {{ access_date }} | **인용 형식**: `[S{번호}]`

#### B.1 회사 1차 출처 (Company Filings & IR)

각 출처마다 8개 필드 기록:
- URL (직접 액세스), 발행 기관, 발행 날짜, 신뢰도(★★★/★★/★), 사용 데이터, 인용 위치

##### [S1] {{ 가장 최근 연간 실적 또는 preliminary 결과 }}
- **URL**:
- **발행 기관**:
- **발행 날짜**:
- **신뢰도**: ★★★
- **사용 데이터**: (예: base year reported revenue, organic vs reported, segment 분리)
- **인용 위치**: `inputs.yaml > base_year_revenue`, `model/bu_model.md`, 본 보고서 §2.3, §Executive Summary

##### [S2] {{ 가장 최근 10-K 또는 사업보고서 }}
- **URL (회사 IR)**:
- **URL (SEC EDGAR / DART)**:
- **발행 기관**:
- **발행 날짜**:
- **신뢰도**: ★★★
- **사용 데이터**: CIK/회사 고유번호, 누적 매출, segment 정의·회계 정책
- **인용 위치**: `inputs.yaml > company.cik`, `model/bu_model.md` 자원 제약

##### [S3] {{ 분기 Investor Presentation }}
- **URL**:
- **발행 기관**:
- **발행 날짜**:
- **신뢰도**: ★★★
- **사용 데이터**:
- **인용 위치**:

##### [S4] {{ 직전 회계연도 10-K }}
##### [S5] {{ 분기 실적 보도자료 (base year volume/price 출처) }}

#### B.2 시장 규모 출처 — 통합 TAM (Approach a)

각 시장에 대해 **최소 3개 독립 출처** cross-check.

##### [S6] {{ 통합 TAM 출처 1 }}
- **URL**:
- **발행 기관**:
- **발행 날짜**:
- **신뢰도**: ★★
- **사용 데이터**: {{ Year }} size $XX.XB, CAGR XX.XX%, {{ End Year }} size $XX.XB
- **인용 위치**: `model/td_model.md` Approach (a), 본 보고서 §3.2

##### [S7] {{ 통합 TAM 출처 2 }}
##### [S8] {{ 통합 TAM 출처 3 }}

#### B.3 시장 규모 출처 — Segment 1 시장 (Approach b)

##### [S9] {{ Segment 1 시장 base — ⭐ 채택 }}
- **URL**:
- **발행 기관**:
- **발행 날짜**:
- **신뢰도**: ★★
- **사용 데이터** (Segment 1 부문 base 시장으로 채택):
  - {{ Year }} size $XX.XB ← Segment 1 base
  - CAGR XX.XX%
- **인용 위치**: `inputs.yaml > top_down.approach_b.{{ segment_1 }}_market`, `model/td_model.md`, 본 보고서 §3.2, §4.2

##### [S10] {{ Segment 1 cross-check 1 }}
##### [S11] {{ Segment 1 cross-check 2 }}

#### B.4 시장 규모 출처 — Segment 2 시장 (Approach b)

##### [S12] {{ Segment 2 시장 base — ⭐ 채택 }}
##### [S13] {{ Segment 2 cross-check }}

#### B.5 거시·산업 인덱스 (Macroeconomic & Industry Reference)

##### [S14] IMF World Economic Outlook (WEO)
- **URL**: https://www.imf.org/en/Publications/WEO
- **발행 기관**: International Monetary Fund
- **발행 날짜**: {{ 가장 최근 release: April / October 20XX }}
- **신뢰도**: ★★★
- **사용 데이터**: 대상 국가 GDP·CPI·환율 forecast
- **인용 위치**: `inputs.yaml > assumptions`, 본 보고서 §3.3

##### [S15] {{ 산업 통계 (협회·정부) }}
- **사용 데이터**: 시장 침투율 한계 (Sanity Check 5)
- **인용 위치**: `model/reconciliation.md` Check 5

#### B.6 회사 식별·검증

##### [S16] {{ 거래소·시세 (Yahoo Finance, KRX 등) }}
- **신뢰도**: ★★ ~ ★★★
- **사용 데이터**: 티커 식별, listing 검증
- **인용 위치**: `inputs.yaml > company`

#### B.7 산업 배경 (규제·정책)

##### [S17] {{ 규제 출처 (FDA, SEC, 금융당국 등) }}
- **신뢰도**: ★★★
- **사용 데이터**: 규제 변화·시행 일정 (Bull/Bear 시나리오 트리거)
- **인용 위치**: 본 보고서 §3.3, `model/bu_model.md` 자원 제약

#### B.8 출처별 신뢰도 요약 매트릭스

| 카테고리 | 1차 (★★★) | 2차 (★★) | 3차 (★) | 합계 |
|---|---|---|---|---|
| 회사 | | | | |
| 통합 TAM 시장 | | | | |
| Segment 1 시장 | | | | |
| Segment 2 시장 | | | | |
| 거시·인덱스 | | | | |
| 회사 식별 | | | | |
| 산업 배경 | | | | |
| Multi-Category 신규 (v3 표준) | | | | |
| **총** | | | | |

#### B.8.5 출처 카테고리 분포 매트릭스 (v3 표준 의무)

5-Category 분류 기준 (자세한 카테고리 정의: `source_playbook.md`):

| 카테고리 | 출처 수 | 출처 ID | 적용 시장/검증 |
|---|---|---|---|
| (a) 시장 리서치 회사 | | [S#] | |
| (b) 회사 직접 IR/공시 | | [S#] | |
| (c) Peer 매출 합산 | | [S#] | |
| (d) 정부·규제·협회 통계 | | [S#] | |
| (e) 학술·산업 분석가 | | [S#] | |

**다양성 등급**: ★★★ Best (5 카테고리 모두 ≥ 1) / ★★ Good (3-4) / ★ Caution (1-2)

**가장 약한 카테고리**: 명시 + 향후 보강 권장 출처

**카테고리 다양성이 결과에 미친 영향**:
- 핵심 가정에 대한 검증 효과
- Sensitivity 폭 변화 (예: ±50% → ±25%)

#### B.9 본문 인용 매핑 (Cross-Reference)

| 산출물 섹션 | 사용 출처 |
|---|---|
| `inputs.yaml > base_year_revenue` | [S1], [S2], [S4] |
| `inputs.yaml > top_down.approach_a` | [S6], [S7], [S8] |
| `inputs.yaml > top_down.approach_b.segment_1` | [S9], [S10], [S11] |
| `inputs.yaml > top_down.approach_b.segment_2` | [S12], [S13] |
| `inputs.yaml > assumptions.inflation` | [S14] |
| `model/td_model.md` Approach (a) | [S6], [S7], [S8] |
| `model/td_model.md` Approach (b) | [S9], [S12] |
| `model/bu_model.md` 자원 제약 | [S2], [S17] |
| `model/reconciliation.md` Check 5 | [S15] |
| 본 보고서 §3.2 | [S6], [S9], [S12] |
| 본 보고서 §3.3 | [S17] |

#### B.10 출처 한계·주의사항

작성 가이드 (각 분석마다 작성):
1. 유료 DB 사용 여부 (사용 못한 paid DB 명시)
2. 시장 리서치 paywall (본문 vs 요약만 인용 여부)
3. 시장 정의 mismatch (출처별 정의 차이)
4. 회사 데이터의 preliminary 여부
5. 추정값 vs 측정값 (segment 분리 출처 명확성)
6. 거시 변수 단순화 (단일 국가 평균인지)
7. 재현성 (액세스 시점, 출처 갱신 가능성)

### C. 방법론 한계
{{ methodology_limitations }}

### D. 참조 문서
- `inputs.yaml` — 입력 파라미터 전체
- `data/market_sources.md` — 시장 규모 외부 소스 메타데이터
- `model/td_model.md` — Top-Down 상세 계산
- `model/bu_model.md` — Bottom-Up 상세 계산
- `model/reconciliation.md` — 격차 분해, sanity check
- `onepager.md` — 1-page 요약본

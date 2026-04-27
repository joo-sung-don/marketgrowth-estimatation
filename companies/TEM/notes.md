# TEM 분석 회고 — Phase A 자동화 우선순위 결정 노트

작성일: 2026-04-26 | 첫 기업 (Tempus AI) 수동 1회 통과 후 회고

---

## Step별 시간 분포 (체감)

| Step | 작업 내용 | 체감 소요 | 자동화 가치 | 비고 |
|---|---|---|---|---|
| S1 | 회사 정의 + base year + organic 분리 | 30분 | **★★★ 높음** | reported→organic 계산이 매번 반복 |
| S2 | 시장 규모 외부 소스 수집·정리 | 1시간 | **★★★ 높음** | WebSearch + 메타데이터 정리가 반복 작업 |
| S3 | TD 매출 path 계산 | 1시간 | **★★★ 매우 높음** | 산식 단순 — 100% 자동화 가능 |
| S4 | BU 매출 path 계산 (5개 sub-driver) | 2시간 | **★★ 중간** | 산식은 자동화 가능하지만 driver 가정은 사람 |
| S5 | Reconciliation + sanity 4개 | 1시간 | **★★★ 매우 높음** | 100% 자동화 가능 (격차 정량화·체크리스트) |
| S6 | 통합 CAGR 산출 | 30분 | **★★★ 매우 높음** | 가중평균만 — 100% 자동화 |
| S7 | 1-pager 작성 | 30분 | **★★ 중간** | Jinja2 템플릿으로 자동화 가능, 결론·리스크는 사람 |
| **총** | | **~6.5시간** | | MVE 목표 1-2일 (8-16h) 내 |

---

## 가장 큰 병목 (시간 기준)

1. **S2 시장 규모 출처 검증** (~1시간) — 5개 소스의 정의가 모두 달라 매번 정합성 판단 필요
2. **S4 driver 가정 설정** (~2시간) — sub-driver별 Volume/Price path를 사람이 결정. 산업 지식이 가장 많이 필요한 부분

---

## Phase A 코딩 우선순위 (회고 기반 재조정)

기존 plan의 우선순위와 비교:

| 항목 | Plan 우선순위 | 실제 회고 후 우선순위 | 이유 |
|---|---|---|---|
| `lib/calc.py` (CAGR, 매출 path) | A4 | **A1** | S3·S5·S6에서 산식 100% 동일 — 가장 큰 시간 절약 |
| `lib/checks.py` (sanity) | A5 | **A2** | S5 자동화로 약 1시간 절약 가능 |
| `templates/onepager` + `lib/render.py` | A6/B1 | **A3** | S7 1-pager 자동 채움 |
| `lib/data_fetch.py` (DART/SEC/yfinance) | A3 | **A4** | 회사 IR 자료가 segment 분리·organic 분리를 다 알려주지 않아 자동화 한계 — yfinance만 우선 |
| `industry_templates/*.yaml` | A2 | A5 | 이미 hybrid 1개 작성. 다음 기업 산업 따라 점진 추가 |
| `templates/inputs_template.yaml` | A1 | A6 | TEM/inputs.yaml 자체가 이미 template 역할 |

**조정 사유**: 회고 결과 데이터 수집(`data_fetch.py`)이 생각보다 자동화 효과가 작음. 회사 사업보고서·IR 발표 텍스트는 LLM 추출이 필요하고, 그것도 매번 검증 필요. 반대로 **계산·sanity·렌더링**은 100% 결정론적이라 자동화 효과 큼.

---

## 자동화 우선 함수 list (Phase A 첫 sprint)

```python
# lib/calc.py
def cagr(start_value, end_value, years) -> float
def apply_growth_path(base, y1_5_growth, y6_10_growth) -> List[float]   # 10년 매출 path
def aggregate_segments(segments: List[List[float]]) -> List[float]      # segment 합산
def implied_market_share(revenue, market) -> float
def revenue_x_volume_price(volume_growth, price_growth) -> float

# lib/checks.py
def check_share_ceiling(share_path, ceiling) -> CheckResult
def check_segment_sum(segments, reported, tolerance=0.05) -> CheckResult
def check_currency_consistency(td_ccy, bu_ccy) -> CheckResult
def check_td_bu_gap(td, bu, threshold=0.10) -> CheckResult

# lib/render.py
def render_onepager(inputs_yaml, model_results) -> str   # Markdown 출력
def render_table(data, headers) -> str

# lib/data_fetch.py — 우선순위 낮춤
def fetch_yfinance_revenue(ticker, years) -> DataFrame   # 가장 우선
# (DART/SEC EDGAR는 segment 분해가 자동화 어려워 후순위)
```

---

## 다음 기업 분석 시 예상 단축 효과

자동화 후 두 번째 기업 시간 예상:

| Step | 1차 (수동) | 2차 (자동화 후) | 단축 |
|---|---|---|---|
| S1 | 30분 | 20분 | -33% |
| S2 | 60분 | 40분 | -33% (출처 정리는 여전히 반자동) |
| S3 | 60분 | 5분 | **-92%** |
| S4 | 120분 | 60분 | -50% (driver 가정만 입력) |
| S5 | 60분 | 5분 | **-92%** |
| S6 | 30분 | 5분 | **-83%** |
| S7 | 30분 | 5분 | **-83%** |
| **총** | **~6.5h** | **~2.3h** | **-65%** |

→ MVE 목표 (두 번째 기업이 첫 기업의 50% 이하) 달성 가능 ✓

---

## 추가 인사이트

1. **inputs.yaml 스키마 검증 결과**: TEM 케이스로 충분히 검증됨. 다음 기업 입력 시 1시간 이내 작성 가능 예상.

2. **Hybrid template 확장성**: healthcare_ai_hybrid.yaml은 Veracyte, NeoGenomics, Exact Sciences 등 다른 hybrid에도 재사용 가능. 산업 template은 하이브리드까지 포함하면 12-15개 정도면 대부분 커버.

3. **격차 임계값 ±10%는 너무 엄격**: 실제 격차가 -40~-49%여서 **재설계** 단계로 분류되었지만, hybrid 기업의 TD-BU 격차는 본질적으로 클 수밖에 없음 (시장 정의 차이가 크기 때문). 임계값을 **±25%**로 조정하거나, 격차 size별 weight 자동 조정 로직을 lib에 넣는 게 현실적.

4. **점유율 ceiling이 binding이 아니었다**는 점이 의외. 다음 기업도 비슷한 패턴이면, sanity check 우선순위에서 점유율 ceiling을 후순위로 옮기고 **자원 제약·시장 침투율**을 우선시.

5. **Bull 시나리오의 자원 제약 cap이 가장 큰 판단 포인트**. TEM AI Apps Bull $6.7B → $3.0B 하향이 결과를 크게 바꿈. 자원 제약 점검 자동화 가치가 생각보다 큼 — Phase B의 풀 sanity check 8개로 조기 확장 검토.

---

## 결론

**Phase A 첫 sprint 작업 우선순위 (재조정)**:
1. `lib/calc.py` — CAGR, growth path, segment aggregation
2. `lib/checks.py` — sanity 4개 + TD-BU gap
3. `lib/render.py` + `templates/onepager_template.md` — Jinja2 1-pager 자동 생성
4. `lib/data_fetch.py` — yfinance 기본만 (DART/SEC는 후순위)

**Phase B 조기 진입 가치 있는 항목**:
- 자원 제약 점검 (sanity 8개로 확장)
- 격차 임계값 동적 조정 로직

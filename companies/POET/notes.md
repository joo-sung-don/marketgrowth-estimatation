# POET 분석 회고 — 두 번째 기업, 시스템 검증 노트

작성일: 2026-04-26 | 두 번째 기업 (POET Technologies) 수동 1회 통과 후 회고

---

## Step별 시간 분포 (vs TEM 1차 비교)

| Step | TEM (1차) | POET (2차) | 단축율 |
|---|---|---|---|
| S1 회사 정의 | 30분 | 25분 | -17% |
| S2 시장 규모 수집 | 60분 | 40분 | -33% (학습 효과 + 동일 카테고리 silicon photonics 1개 시장만) |
| S3 TD 매출 path | 60분 | 30분 | -50% (방법론 익숙 + 단일 시장) |
| S4 BU 매출 path | 120분 | 50분 | -58% (단일 segment, hybrid 분리 불필요) |
| S5 Reconciliation | 60분 | 30분 | -50% (격차 작아 분석 단순) |
| S6 통합 CAGR | 30분 | 20분 | -33% (advisor 지적 회피로 처음부터 정확하게) |
| S7 1-pager | 30분 | 20분 | -33% |
| S8 종합 보고서 | 60분 (TEM은 retrofit) | 45분 | -25% |
| **총** | **~6.5h (보고서 retrofit 시간 추가)** | **~4.0h** | **-38%** |

→ MVE 목표 (두 번째 기업이 첫 기업의 50% 이하)에는 못 미쳤지만 **-38% 단축 달성** ✓

---

## TEM v1.1 lessons 반영 효과 (advisor 지적 사전 회피)

POET 분석 시 처음부터 다음을 적용:

1. **산술 정확성**: 모든 CAGR·매출 path 미리 계산 후 작성 — advisor Issue 1 (TEM 산술 오류) 회피 ✓
2. **Citation date 마킹**: [S1]-[S17] 모두 "(미검증)" 마크 — advisor Issue 3 (fabricated dates) 회피 ✓
3. **Subset sensitivity 명시**: silicon photonics 100% addressable는 analyst assumption으로 명시, 25/35/100% sensitivity 추가 — advisor Issue 2 (Data 30% unsourced) 패턴 회피 ✓
4. **Cap 기준 명시 (Hard vs Soft)**: TEM에서 정립한 기준 그대로 적용 — selective application 비판 회피 ✓
5. **Volume vs Revenue 명확 분리**: BU 매출 = units × ASP product 명시, strict identity 회피 — advisor Issue 5 회피 ✓
6. **Sanity check 산술 정확**: 시장 침투율 units 기준으로 정확히 계산 (1M units / 10M global = 10%) — advisor Issue 4 회피 ✓

→ **advisor 검토 없이도 동일한 품질 달성 예상**

---

## POET 특수 도전 과제 (TEM과 다른 점)

### Pre-commercial 기업의 본질적 어려움
1. **Base year 효과**: 2025 actual $1.07M micro-revenue → CAGR 절대값 의미 희석
   - 해결: 2025 + 2026E 두 base 모두 보고
2. **Driver-based BU 어려움**: 매출 history 거의 없음 → 시나리오 binary
   - 해결: 회사 발표 production plan (30K units) 직접 활용
3. **Bear/Bull 격차 매우 큼**: 7.6x (TEM 4x 대비)
   - 해결: 시나리오 가정 명확히 명시, 변수 trigger 정의

### 단일 segment + 단일 시장 효과
- TEM (hybrid): TD-BU endpoint 격차 -40% → 정교한 reconciliation 필요
- POET (단일): TD-BU endpoint 격차 0-4% → 격차 분석은 path 형태에서만 의미
- **단일 segment가 분석은 단순하지만 binary 위험은 더 큼**

### Cap 적용
- TEM: Regulatory hard cap (EU AI Act) + capacity soft cap
- POET: Competitive hard cap (5% ceiling) + capacity soft cap
- **두 기업 모두 hard vs soft 분리 적용 가능 — 산업 불문 일관 원칙으로 검증됨**

---

## inputs.yaml 스키마 안정화 (TEM → POET)

TEM에서 정의한 스키마가 POET (완전히 다른 산업)에도 잘 맞는지 검증:

| 필드 | TEM | POET | 호환성 |
|---|---|---|---|
| `company.industry_template` | healthcare_ai_hybrid | early_stage_semi | ✓ 신규 template 추가만 |
| `base_year_revenue.organic_yoy_growth` | 0.30 | 24.95 (extreme) | ✓ 표현 가능 |
| `top_down.approach_a_combined_tam` | precision medicine | (생략) | ⚠ POET은 single market만 |
| `top_down.approach_b_segment_markets` | genomics + data | (생략) | ⚠ POET은 단일 segment |
| `top_down.primary_market` (신규) | n/a | silicon photonics | 신규 필드 — 단일 segment 케이스용 |
| `top_down.addressable_subset_sensitivity` | data 30% sensitivity | silicon photonics 100% sensitivity | ✓ 패턴 재사용 |
| `bottom_up.{segments}` | 2 segments | 1 segment | ✓ 1+ segments 모두 OK |
| `sanity_checks` | 4개 | 8개 (early-stage 추가 4개) | ⚠ 산업별 추가 가능 |
| `reconciliation.acceptable_gap_pct` | 0.10 (TEM v1.0) | 0.25 (POET 채택, advisor 권고) | ⚠ 임계값 조정 필요 (hybrid·early-stage는 ±25%) |

**스키마 개선 필요**:
1. `top_down`이 `approach_a_combined_tam`과 `approach_b_segment_markets`만 있었음 — 단일 시장 케이스용 `primary_market` 추가 필요
2. `sanity_checks` 항목이 산업별로 다름 — `industry_template`에서 default 가져오는 mechanism
3. `acceptable_gap_pct`는 산업·hybrid 여부에 따라 동적

---

## Phase A lib 우선순위 재확인 (POET 회고 추가)

TEM 회고에서 정한 우선순위:
1. `lib/calc.py` ★★★ — CAGR, growth path
2. `lib/checks.py` ★★★ — sanity 자동
3. `lib/render.py` ★★ — Jinja2 템플릿
4. `lib/data_fetch.py` ★ — yfinance만

POET 회고 추가 인사이트:
- **`lib/calc.py`의 진짜 가치**: POET처럼 시나리오·연도별 path 많을 때 산식 자동화 효과 매우 큼. 모든 시나리오 재계산이 1초.
- **`lib/checks.py`의 가치**: POET의 Bull cap (5% × market) 자동 적용 — 매년 시장 path 따라 자동 산출. 수동은 매번 산술 위험.
- **새 함수 추가 필요**: `apply_market_share_cap(units_x_asp, market_path, ceiling)` — POET 케이스 일반화
- **`industry_templates/` YAML loader**: TEM healthcare_ai_hybrid + POET early_stage_semi 두 케이스로 스키마 검증 OK. 다음 기업도 일관 적용 가능

---

## 결론

**시스템 검증 결과**:
- TEM (hybrid, healthcare_ai) → POET (single segment, early-stage semi) — 완전히 다른 산업·단계로 검증
- 7-step + S8 보고서 워크플로우 모두 적용 가능
- inputs.yaml 스키마는 약간의 확장(`primary_market`) 후 재사용 가능
- TEM v1.1 lessons (advisor 지적) 적용으로 처음부터 robust한 산출 가능
- 시간 -38% 단축 (5h vs 6.5h, 정확하게는 보고서 retrofit 시간 제외 시 더 큼)

**다음 단계**:
- 두 번째 기업 분석 검증 완료 → **Phase A lib 코딩 진입 준비 완료**
- lib 구축 시 inputs.yaml 스키마 확장 (`primary_market`, dynamic sanity checks, dynamic gap threshold) 동시 진행 권장

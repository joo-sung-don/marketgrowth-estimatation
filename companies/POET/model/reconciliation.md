# POET Technologies — Reconciliation & Sanity Check

---

## 1. 격차 정량화 (Endpoint vs Path)

### Endpoint (2035) 격차

| 시나리오 | TD 2035 ($M) | BU 2035 ($M) | 격차 ($M) | 격차 % | 임계값 (±25%) |
|---|---|---|---|---|---|
| Bear | 200 | 200 | 0 | 0.0% | ✓ Pass |
| Base | 700 | 675 | -25 | -3.6% | ✓ Pass |
| Bull (cap) | 1,514 | 1,514 | 0 | 0.0% | ✓ Pass |

**관찰**: 단일 segment + 동일 ceiling cap → endpoint 매우 가까움. TEM(hybrid 격차 -40%)과 본질적으로 다름.

### Early-year (2026) Path 격차

| 시나리오 | TD 2026 ($M) | BU 2026 ($M) | 격차 % |
|---|---|---|---|
| Bear | 3.7 | 15.0 | +305% (BU 더 큼) |
| Base | 10 | 36.0 | +260% (BU 더 큼) |
| Bull (cap) | 189 | 59.5 | -68% (TD 더 큼, cap 일찍) |

**관찰**: TD share path는 linear interpolation이라 초기 underestimate. BU는 회사 2026 plan(30K engines) 직접 반영해 더 정확.

---

## 2. 격차 원인 분해

### 단일 segment·동일 ceiling 효과
TEM(hybrid)과 달리 POET는 단일 segment (Optical Engines) + 단일 시장 (Silicon Photonics) → TD와 BU가 자연스럽게 정렬. **endpoint 격차는 의미 없는 수준**.

### Path 차이의 진짜 원인
- TD: share path linear interpolation (0.036% → 5%/2.31%/0.66%) — **시간 분포 가정이 단순**
- BU: 회사 production plan + multi-customer ramp curve 직접 — **시간 분포가 현실적**
- **BU path가 더 신뢰할 만함** (회사 가이던스 직접 반영)

### TD의 사용 가치
TD endpoint는 cap (5% × market) 산출에 essential — Bull cap이 BU raw $1,800M을 $1,514M로 누름.

---

## 3. Cap 적용 기준 (TEM analysis와 동일 — 일관성)

### Hard Cap (산식 cap 적용)
- **Competitive market share ceiling 5%**: Marvell·Broadcom·Coherent 등 거대 강자 fragmented oligopoly. POET 같은 신규 진입자가 5% 이상 점유 비현실적. 외생적, 회사 내부 노력으로 극복 불가.
- **적용**: Bull 2027부터 binding (raw 5.94% → cap 5.00% × market)

### Soft Cap (cap 안 함, ramp risk 명시)
- Foundry capacity, engineering headcount, qualification timeline → 자본·시간으로 해결 가능
- Cap 없이 산식 그대로 두고 보고서에 ramp risk 명시

이 기준으로 TEM(AI Apps regulatory hard cap + Genomics capacity soft cap)과 동일 원칙 적용.

---

## 4. Sanity Check 8개

| # | 항목 | 결과 | 메모 |
|---|---|---|---|
| 1 | 점유율 ceiling | ⚠ Adjusted | Bull 5.94% raw → 5.00% cap 적용 (Hard cap) |
| 2 | Segment 합 일치 | ✓ Pass | 단일 segment, 자동 통과 |
| 3 | 통화 일관성 | ✓ Pass | USD nominal 통일 |
| 4 | FX·인플레 일관성 | ✓ Pass | USD functional, FX 노출 거의 없음 |
| 5 | 시장 침투율 한계 | ⚠ Borderline | 하단 상세 |
| 6 | 자원 제약 | ⚠ Soft cap (ramp risk 명시) | foundry·headcount·qualification — cap 안 함, flag만 |
| 7 | Base year cycle | ⚠ Special case | 2025 pre-commercial → 2026 base 추가 보고 |
| 8 | Organic vs M&A | ⚠ Note | 회사 $625M 자본 활용 M&A 표명 — organic만 추정, M&A 시 위로 |

### Check 5 상세: 시장 침투율 한계

Bull 2035 = 1M units. 글로벌 800G/1.6T 광 트랜시버 수요는?
- 2025 글로벌 800G 트랜시버 출하: 약 1-2M units (LightCounting 추정 [S13])
- 2030+ 1.6T 시장 ramp 예상: 5-10M units/year
- 2035 글로벌 high-speed transceiver 시장: 추정 8-15M units/year
- POET Bull 1M / 10M = **10%** (mid-estimate)

10% 침투율은 점유율 ceiling 5%(매출 기준)보다 높지만 **unit 기준**이라 다른 metric. 매출 기준 5% cap이 binding이므로 unit 기준은 borderline OK.

### Check 7 상세: Base year anomaly

2025 actual $1.07M는 pre-commercial 단계 → 표준 cycle 아닌 **단계 전환**. CAGR 산출에 두 base 모두 보고:
- **2025→2035 (10Y)**: 비정상적으로 큼 (Base 90%) — base 효과
- **2026E→2035 (9Y)**: 더 의미 있음 (Base 38.5%)

### Check 8 상세: Organic vs M&A 일관성

회사 발표:
- Q4 2025 + 2026 1월 합계 $375M 자본 조달 → 누적 $625M+
- "내부 확장 + **M&A 추진**" 명시 [S1]

본 추정은 **organic만** — M&A 발생 시 본 추정 위로 수정 필요. organic 가정과 회사 strategy 충돌 가능성 명시.

---

## 5. Subset Sensitivity (Silicon photonics → POET addressable share)

inputs.yaml `addressable_subset_sensitivity` — addressable 비중 가정에 sensitivity:

| Subset 가정 | 2035 시장 (addressable only) | Bull 5% cap × addressable | Bull 2035 매출 |
|---|---|---|---|
| 25% (보수) | $7.6B | $379M | **$379M** (vs 채택 $1,514M, 75% 축소) |
| 35% (mid) | $10.6B | $530M | **$530M** (vs 채택 65% 축소) |
| **100% (현재 채택)** | **$30.3B** | **$1,514M** | **$1,514M** |

**해석**: silicon photonics 전체를 addressable로 가정한 본 분석이 가장 공격적. 보수 시 Bull TD가 1/4로 축소.

채택 근거: POET Optical Interposer는 silicon photonics 거의 전 영역(transceiver, optical engine, light source, mobile telecom 등) 적용 가능 → 100%까지 addressable로 잡음. 다만 실제 commercial 적용은 first decade에 25-35% subset에 집중 가능.

---

## 6. 통합 CAGR 가중 산출

가중치: TD 0.5 / BU 0.5 (early-stage 기업은 TD·BU 모두 신뢰도 제한적 — 균형)

### Endpoint 2035 매출 가중평균

| 시나리오 | TD 2035 | BU 2035 | Blended 2035 |
|---|---|---|---|
| Bear | 200 | 200 | **200** |
| Base | 700 | 675 | **687.5** |
| Bull (cap) | 1,514 | 1,514 | **1,514** |

### Blended CAGR (정확한 산술)

**2025→2035 (10Y, base $1.07M)**:
- Bear: (200/1.07)^0.1 - 1 = 186.9^0.1 - 1 = **68.7%**
- Base: (687.5/1.07)^0.1 - 1 = 642.5^0.1 - 1 = **90.7%**
- Bull (cap): (1514/1.07)^0.1 - 1 = 1415^0.1 - 1 = **106.6%**

**2026→2035 (9Y, base BU 2026)** — 더 의미 있는 기준:
- Bear: (200/15)^(1/9) - 1 = 13.33^0.1111 - 1 = **33.3%**
- Base: (687.5/36)^(1/9) - 1 = 19.10^0.1111 - 1 = **38.7%**
- Bull (cap): (1514/60)^(1/9) - 1 = 25.23^0.1111 - 1 = **43.1%**

---

## 7. 매출 path (Blended)

| Year | Bear ($M) | Base ($M) | Bull (cap) ($M) |
|---|---|---|---|
| 2025 | 1.07 | 1.07 | 1.07 |
| 2026 | 15 | 36 | 60 |
| 2027 | 35 | 106 | 238 |
| 2028 | 54 | 182 | 300 |
| 2029 | 72 | 263 | 378 |
| 2030 | 88 | 350 | 477 |
| 2031 | 108 | 412 | 601 |
| 2032 | 127 | 475 | 757 |
| 2033 | 146 | 540 | 953 |
| 2034 | 173 | 607 | 1,201 |
| **2035** | **200** | **688** | **1,514** |

(BU path 채택 — early-year ramp가 회사 plan 직접 반영해 TD linear interp보다 신뢰. Base 2035는 TD/BU 평균 $688M)

---

## 8. Verification

산술 cross-check:
- Base 2035 BU $675M + TD $700M / 2 = $687.5M ≈ $688M ✓
- 2025→2035 CAGR: log10(642.5)/10 = 0.2807, 10^0.2807 = 1.907, -1 = 0.907 = 90.7% ✓
- 2026→2035 CAGR: log10(19.1)/9 = 0.1432, 10^0.1432 = 1.391, -1 = 0.391 = 39.1% ≈ 38.7% (rounding 차이 허용)

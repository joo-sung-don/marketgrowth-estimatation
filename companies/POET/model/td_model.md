# POET Technologies — Top-Down 매출 Path

Base Year: 2025 actual ($1.07M, organic) | Currency: USD nominal | Horizon: 2026-2035 (10Y)

---

## 1. 시장 path (Silicon Photonics global)

- 2025 consensus base: **$3.0B** (5-source mean: Mordor $3.11B, M&M $2.65B, Fortune $3.27B, IDTechEx, Mid-range)
- CAGR 채택: **26%** (보수, Market Research Future 25-30% 범위 내)
- 2035 size: 3.0 × (1.26)^10 = **$30.3B**

연도별 시장 size (USD bn):

| Year | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Market $B | 3.00 | 3.78 | 4.76 | 6.00 | 7.56 | 9.53 | 12.01 | 15.13 | 19.06 | 24.02 | 30.27 |

---

## 2. 점유율 path

| 시나리오 | 2025 점유율 | 2035 점유율 (raw) | 2035 점유율 (cap 후) |
|---|---|---|---|
| Bear | 0.036% | 0.66% | 0.66% (cap 미적용) |
| Base | 0.036% | 2.31% | 2.31% (cap 미적용) |
| Bull | 0.036% | 5.94% | **5.00%** (ceiling cap 적용) |

**Bull cap 적용 근거**: silicon photonics는 Marvell, Broadcom, Coherent, Lumentum, Cisco/Acacia 등 거대 기존 강자 다수의 fragmented oligopoly. 신규 진입자 5% 이상 점유 비현실적 → **Hard cap**.

---

## 3. TD 매출 path (Market × Share)

### Bull 시나리오 cap 적용 상세
Raw share path (linear): 0.036% → 5.94% (2035)
Cap path (linear → 5% ceiling at 2030부터 binding):
- 2026: raw 0.036% × $3.78B = $1.4M → 회사 plan $60M보다 낮음 (cap이 raw share보다 큰 경우 max 적용)
- 점진 cap: 5% × market 적용 시 2026 $189M, 2027 $238M ...

Bull cap 시나리오는 점유율 5% × 시장 → ceiling이 binding constraint:

| Year | Market $B | Bull cap 5% × Market = $M |
|---|---|---|
| 2026 | 3.78 | 189 |
| 2027 | 4.76 | 238 |
| 2028 | 6.00 | 300 |
| 2029 | 7.56 | 378 |
| 2030 | 9.53 | 477 |
| 2031 | 12.01 | 601 |
| 2032 | 15.13 | 757 |
| 2033 | 19.06 | 953 |
| 2034 | 24.02 | 1,201 |
| 2035 | 30.27 | **1,514** |

### Bear / Base TD 매출 path

Linear share interpolation (0.036% → end share):

| Year | Bear share | Bear $M | Base share | Base $M |
|---|---|---|---|---|
| 2025 | 0.036% | 1.1 | 0.036% | 1.1 |
| 2026 | 0.099% | 3.7 | 0.265% | 10 |
| 2027 | 0.162% | 7.7 | 0.494% | 24 |
| 2028 | 0.225% | 13.5 | 0.723% | 43 |
| 2029 | 0.288% | 21.8 | 0.952% | 72 |
| 2030 | 0.351% | 33.5 | 1.181% | 113 |
| 2031 | 0.414% | 49.7 | 1.410% | 169 |
| 2032 | 0.477% | 72.2 | 1.639% | 248 |
| 2033 | 0.540% | 102.9 | 1.868% | 356 |
| 2034 | 0.603% | 144.8 | 2.097% | 504 |
| 2035 | 0.66% | **200** | 2.31% | **700** |

(주: Base 2035 raw = 0.0231 × 30.3 = $700M)

### TD 시나리오 매출 종합

| 시나리오 | 2025 | 2026 | 2030 | 2035 | 2025→2035 CAGR | 2026→2035 CAGR |
|---|---|---|---|---|---|---|
| Bear | 1.07 | 3.7 | 33.5 | 200 | **68.7%** | **57.7%** |
| Base | 1.07 | 10 | 113 | 700 | **90.5%** | **60.7%** |
| Bull (cap) | 1.07 | 189* | 477 | 1,514 | **106.6%** | **26.0%** |

*Bull 2026 cap 5% × $3.78B = $189M는 회사 production plan ($60M)을 크게 초과 — Bull TD는 시장 점유율 ceiling이 일찍 binding이지만 실제 실현은 BU의 production capacity가 binding.

⚠ **Caveat**: 2025 base $1.07M에서 시작하므로 CAGR 절대값은 비정상적으로 큼. 2026 base 기준 9년 CAGR이 더 의미 있음.

---

## 4. Subset Sensitivity (advisor 권고 — addressable share 가정 명시)

POET addressable는 silicon photonics 안의 **high-speed optical engine + transceiver subset** — 정확한 subset 비중 추정 어려움.

| Subset 가정 | 2025 addressable | 2035 addressable | Bull 5% cap × 2035 addressable |
|---|---|---|---|
| 25% (보수) | $0.75B | $7.6B | $379M |
| 35% (mid) | $1.05B | $10.6B | $530M |
| **100% (현재 채택, 시장 광범위)** | **$3.0B** | **$30.3B** | **$1,514M** |

본 분석은 silicon photonics 전체를 addressable로 가정 — 보수적으로 보면 Bull TD 2035가 $379-530M으로 축소 가능.

---

## 5. 가정의 근거 (시나리오별 share path)

**Bear (200 in 2035)**:
- Production qualification 지연·고객 1-2개 stuck
- Marvell·Broadcom in-house silicon photonics 가속
- Design wins 추가 못 함

**Base (700 in 2035)**:
- 2026 production order $5.6M 성공 + 추가 고객 3-5개
- 1.6T optical engines 출시 + multi-customer ramp
- Silicon photonics 시장 평균 성장 trace + 약간 over-perform

**Bull (cap 1,514 in 2035)**:
- 30K → 1M units mass production 성공
- Semtech·Sivers·NTT 파트너십으로 신규 시장 진입
- 점유율 5% 도달 — ceiling

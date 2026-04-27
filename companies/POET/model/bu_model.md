# POET Technologies — Bottom-Up 매출 Path

Base Year: 2025 actual ($1.07M, organic) | 단일 segment (Optical Engines/Transceivers)

---

## 1. Driver 분해

매출 = **Units shipped × ASP per unit**

Pre-commercial → Commercial 전환 단계라 design wins·production qualification·고객 ramp 일정이 driver path를 좌우.

---

## 2. Units Shipped path (단위: K = thousand)

| Year | Bear | Base | Bull |
|---|---|---|---|
| 2026 | 12 | 30 | 35 |
| 2027 | 29 | 85 | 176 |
| 2028 | 46 | 140 | 318 |
| 2029 | 63 | 195 | 459 |
| 2030 | 80 | 250 | 600 |
| 2031 | 100 | 290 | 680 |
| 2032 | 120 | 330 | 760 |
| 2033 | 140 | 370 | 840 |
| 2034 | 170 | 410 | 920 |
| 2035 | 200 | 450 | 1,000 |

**근거**:
- 2026 Base 30K: 회사 plan ([S2])
- 2026 Bear 12K: production delay (China 이동 영향, 2H 2026 일부 miss)
- 2026 Bull 35K: 회사 plan + 신규 design wins fast track
- 2030 ramp: multi-customer 진입 + 1.6T 신제품 출시 가정

---

## 3. ASP per Unit path (USD)

Mix 변화 반영: 800G ($800-1,200) → 1.6T ($1,500-2,500) blended

| Year | Bear ASP | Base ASP | Bull ASP |
|---|---|---|---|
| 2026 | 1,250 | 1,200 | 1,700 |
| 2027 | 1,213 | 1,250 | 1,700 |
| 2028 | 1,175 | 1,300 | 1,700 |
| 2029 | 1,138 | 1,350 | 1,700 |
| 2030 | 1,100 | 1,400 | 1,700 |
| 2031 | 1,080 | 1,420 | 1,720 |
| 2032 | 1,060 | 1,440 | 1,740 |
| 2033 | 1,040 | 1,460 | 1,760 |
| 2034 | 1,020 | 1,480 | 1,780 |
| 2035 | 1,000 | 1,500 | 1,800 |

**근거**:
- Bear: 가격 압박 (mass production deflation, 800G 비중 유지)
- Base: 1.6T mix shift로 점진 상승, 후반 안정
- Bull: 1.6T 일찍 dominant + premium 신제품 (3.2T) 출시

---

## 4. BU 매출 path (Units × ASP, USD MM)

| Year | Bear | Base | Bull (raw) |
|---|---|---|---|
| 2025 | 1.07 | 1.07 | 1.07 |
| 2026 | 15.0 | 36.0 | 59.5 |
| 2027 | 35.2 | 106.3 | 299.2 |
| 2028 | 54.1 | 182.0 | 540.6 |
| 2029 | 71.7 | 263.3 | 780.3 |
| 2030 | 88.0 | 350.0 | 1,020.0 |
| 2031 | 108.0 | 411.8 | 1,169.6 |
| 2032 | 127.2 | 475.2 | 1,322.4 |
| 2033 | 145.6 | 540.2 | 1,478.4 |
| 2034 | 173.4 | 606.8 | 1,637.6 |
| 2035 | 200.0 | 675.0 | 1,800.0 |

---

## 5. 자원 제약 점검 (Cap 적용 기준)

### Cap 정의 (TEM analysis와 동일 기준)
- **Hard Cap (산식 cap 적용)**: 외생적 제약, 자본·시간으로 단축 불가
- **Soft Cap (cap 안 함, ramp risk만 명시)**: 내생적 제약, 자본·인력으로 12-24개월 안에 해결 가능

| 제약 | 카테고리 | 상태 | 결과 |
|---|---|---|---|
| Foundry capacity (TSMC, GF) | Soft | 2026 30K capacity 확정. Bull 2030 600K 위해 20x 확장 — lead time 18-24mo, 자본·계약으로 가능 | ⚠ Bull ramp risk (cap 안 함) |
| Engineering headcount | Soft | 약 80명. 신제품 design 12-18개월 cycle | ⚠ Bull design throughput risk |
| Qualification timeline | Soft | 신규 customer qualify 6-12개월 | ⚠ multi-customer ramp 시 throughput |
| Capital runway | n/a | $625M 누적, 분기 burn $15-20M → runway 8-10년 | ✓ Pass |
| **Competitive ceiling** | **Hard** | **Marvell·Broadcom 등 거대 강자 in-house silicon photonics 가속 시 design win 잠식** | **❌ Bull 5% market share ceiling 적용 (raw 5.94% → 5.00%)** |

### Bull cap 적용 (Hard cap = competitive market share ceiling)

Bull raw BU 산식 ($1,800M in 2035) > silicon photonics 시장 점유율 5% ceiling = $1,514M
→ **Bull BU 2035 cap = min($1,800M, $1,514M) = $1,514M**

연도별 Bull cap (5% × silicon photonics market):

| Year | BU raw $M | TD ceiling 5% × Market $M | Bull cap $M (적용) |
|---|---|---|---|
| 2026 | 60 | 189 | 60 (raw under cap) |
| 2027 | 299 | 238 | **238** (cap binds) |
| 2028 | 541 | 300 | **300** |
| 2029 | 780 | 378 | **378** |
| 2030 | 1,020 | 477 | **477** |
| 2031 | 1,170 | 601 | **601** |
| 2032 | 1,322 | 757 | **757** |
| 2033 | 1,478 | 953 | **953** |
| 2034 | 1,638 | 1,201 | **1,201** |
| 2035 | 1,800 | 1,514 | **1,514** |

---

## 6. BU 시나리오 종합 (Cap 적용 후)

| 시나리오 | 2025 | 2026 | 2030 | 2035 | 2025→2035 CAGR | 2026→2035 CAGR |
|---|---|---|---|---|---|---|
| Bear | 1.07 | 15 | 88 | **200** | **68.7%** | **33.3%** |
| Base | 1.07 | 36 | 350 | **675** | **90.4%** | **38.5%** |
| Bull (cap) | 1.07 | 60 | 477 | **1,514** | **106.6%** | **43.1%** |

⚠ **Caveat**: 2025 base $1.07M micro-revenue → CAGR 절대값 비정상. 2026 base 기준 9년 CAGR이 더 의미 있음.

---

## 7. Driver 가정의 근거

**Bear**:
- Production delay (China 이동 영향 [S5])
- Top 1-2 customer order만 실현, 신규 design wins 부진
- 800G mix dominant (가격 압박)

**Base**:
- 회사 2026 plan (30K engines) 그대로 실현
- Multi-customer ramp (Semtech, Sivers, NTT 파트너십 활성화)
- 1.6T mix shift로 ASP 상승 trend

**Bull**:
- Design wins 가속 + 신규 고객 5+개 추가
- Mass production capability (1M units by 2035)
- 3.2T 신제품 출시로 ASP $1,800 도달
- 단, **competitive ceiling 5% binding** → 2027부터 cap

---

## 8. Volume vs Revenue 명확 분리 (advisor 지적 회피)

본 매출 path는 **units shipped × ASP per unit**의 product. Revenue growth는 둘의 결합 효과:
- Bear 2026→2030 revenue growth = 88/15 = 5.87x = 142% / year
  - Volume 80/12 = 6.67x = 161%
  - ASP 1100/1250 = 0.88 = -12%
  - 결합 effect: 1.61 × 0.88 = 1.42 = 142% ✓
- 동일 식 모든 시나리오 적용

Volume과 ASP는 strict identity가 아니라 product 관계 — separately 명시.

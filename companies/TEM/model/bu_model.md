# Tempus AI — Bottom-Up 매출 Path

Base Year: 2025 organic | Currency: USD nominal | Horizon: 2026-2035

---

## Genomics 부문 ($585M base)

### Oncology ($380M base)

매출 성장 = (1 + volume) × (1 + price) − 1

| 시나리오 | Y1-5 vol | Y1-5 price | Y1-5 rev growth | Y6-10 vol | Y6-10 price | Y6-10 rev growth |
|---|---|---|---|---|---|---|
| Bear | 10% | 0% | 10.0% | 5% | 0% | 5.0% |
| Base | 18% | 2% | 20.4% | 10% | 2% | 12.2% |
| Bull | 25% | 4% | 30.0% | 15% | 4% | 19.6% |

| 시나리오 | 2025 | 2030 | 2035 |
|---|---|---|---|
| Bear | 380 | 612 | **781** |
| Base | 380 | 959 | **1,708** |
| Bull | 380 | 1,411 | **3,499** |

### Hereditary ($165M base)

| 시나리오 | Y1-5 vol | Y1-5 price | Y1-5 rev growth | Y6-10 vol | Y6-10 price | Y6-10 rev growth |
|---|---|---|---|---|---|---|
| Bear | 8% | -2% | 5.8% | 4% | -2% | 1.9% |
| Base | 15% | 0% | 15.0% | 8% | 0% | 8.0% |
| Bull | 22% | 2% | 24.4% | 12% | 2% | 14.2% |

| 시나리오 | 2025 | 2030 | 2035 |
|---|---|---|---|
| Bear | 165 | 219 | **241** |
| Base | 165 | 332 | **488** |
| Bull | 165 | 491 | **955** |

### Other Genomics ($40M base)

| 시나리오 | Y1-5 | Y6-10 | 2030 | 2035 |
|---|---|---|---|---|
| Bear | 5% | 3% | 51 | **59** |
| Base | 10% | 5% | 64 | **82** |
| Bull | 15% | 8% | 80 | **118** |

### Genomics 합계

| 시나리오 | Onc | Hered | Other | **2035 Total** |
|---|---|---|---|---|
| Bear | 781 | 241 | 59 | **$1,081M** |
| Base | 1,708 | 488 | 82 | **$2,278M** |
| Bull | 3,499 | 955 | 118 | **$4,572M** |

---

## Data & Applications 부문 ($316M base)

### Data Licensing ($250M base)

매출 성장 ≈ (NRR − 1) + 신규계약 효과 단순화:

| 시나리오 | NRR | 신규계약 Y1-5 | 매출 growth Y1-5 | 매출 growth Y6-10 |
|---|---|---|---|---|
| Bear | 1.00 | 10% | 8% | 4% |
| Base | 1.10 | 20% | 18% | 10% |
| Bull | 1.20 | 30% | 28% | 18% |

| 시나리오 | 2025 | 2030 | 2035 |
|---|---|---|---|
| Bear | 250 | 367 | **447** |
| Base | 250 | 572 | **921** |
| Bull | 250 | 859 | **1,966** |

### AI Applications ($66M base) — 낮은 base, 폭발 가능성

| 시나리오 | Y1-5 | Y6-10 | 2030 | 2035 |
|---|---|---|---|---|
| Bear | 30% | 15% | 245 | **493** |
| Base | 50% | 25% | 501 | **1,529** |
| Bull | 80% | 40% | 1,247 | **6,706** |

**Bull 캡션**: AI Applications 2035 = $6.7B는 EU AI Act/FDA SaMD 규제·data engineering capacity 제약으로 실현 어려움. Bull은 ceiling 시나리오로 해석 (실제로는 Base+α 정도가 더 현실적).

### Data 합계

| 시나리오 | Licensing | AI Apps | **2035 Total** |
|---|---|---|---|
| Bear | 447 | 493 | **$940M** |
| Base | 921 | 1,529 | **$2,450M** |
| Bull | 1,966 | 6,706 | **$8,672M** |

---

## Bottom-Up Total

| 시나리오 | Genomics | Data | **2035 Total** | 2035/2025 | **CAGR** |
|---|---|---|---|---|---|
| Bear | 1,081 | 940 | **$2,021M** | 2.24x | **8.4%** |
| Base | 2,278 | 2,450 | **$4,728M** | 5.25x | **18.0%** |
| Bull | 4,572 | 8,672 | **$13,244M** | 14.70x | **30.7%** |

---

## 자원 제약 점검

### Cap 적용 기준 (advisor 검토 반영, v1.1)

자원 제약은 두 종류. 일관된 처리 위해 다음과 같이 정의:

- **Hard Cap (반드시 산식에 cap 반영)**: 외생적 제약, 자본·인력 투입으로 단축 불가능한 절대 lead time. 예: 규제 승인 timeline, 임상시험 단계.
- **Soft Cap (cap 안 함, ramp risk만 명시)**: 내생적 제약, 자본·인력 투입으로 12-24개월 안에 해결 가능. 예: lab capacity, sales force, data engineering 인력.

이 기준에 따라 동일 시나리오(Bull) 안에서도 cap 처리가 다른 것은 **임의가 아니라 제약 본질의 차이**에 기반.

### Genomics (Soft Cap → cap 적용 안 함, ramp risk만 flag)

- **Lab capacity**: 2025년 utilization 60-70% 추정. Base 시나리오(2030 매출 약 $1.4B, 약 2배) 위해 capex $50-80M/year 5년 누적 → 약 $300-400M 필요. IPO 자금($400M+) cover 가능. ✓ Pass
- **Sales force**: 종양학 영업 350 → 600+ 필요. 12-18개월 ramp lead time. Bull은 borderline이지만 ramp 가능. ⚠ Soft Cap (flag만, 산식 cap 안 함)
- **Bull Oncology +25% volume × 5y**: lab capacity ~3x 필요 (lead time 1-2y) + sales force 600+ (12-18mo) — 모두 Soft cap 카테고리. 산식 그대로 두고 ramp risk 명시.

### Data

- **Data engineering (Soft Cap)**: 200명 base. Base 시나리오(매출 8x) 위해 600-800명 필요. 헬스케어 AI 인력 시장 경쟁 치열하나 인력 확보로 해결. ⚠ Base 후반부 challenge — flag만
- **Regulatory (Hard Cap)**: EU AI Act 2026 단계적 시행, FDA SaMD 가이드라인. AI Applications 출시 timeline은 외생 제약 — capex로 단축 불가. **❌ Bull AI Apps Hard Cap 적용 필수**

### 자원 제약 적용 후 BU 조정

- Bear: 변경 없음
- Base: 변경 없음 (모든 제약 borderline 통과 — Soft cap 카테고리)
- **Bull AI Apps Hard Cap 적용**: 2035 $6,706M → $3,000M (50% 하향, 규제 lead time 반영)
  - Bull Data 합계: 1,966 + 3,000 = $4,966M
  - Bull Total: 4,572 + 4,966 = **$9,538M** → CAGR **26.6%**
- **Bull Genomics Soft Cap (cap 안 함)**: 산식 그대로 $4,572M 유지, 보고서에 ramp risk 명시
  - Lab capacity 3x 확장 시 capex $300-500M 추가 필요
  - Sales force 600+ ramp 12-18mo
  - 둘 다 IPO 자금·인력 시장으로 가능 범위 → cap 미적용 정당화

---

## 최종 BU 결과 (자원 제약 반영 후)

| 시나리오 | 2035 Revenue | CAGR (10Y) |
|---|---|---|
| Bear | $2,021M | **8.4%** |
| Base | $4,728M | **18.0%** |
| Bull | $9,538M | **26.6%** |

---

## Driver path 가정의 근거

**Oncology**:
- 2025년 volume +26% 회사 발표를 base year 기준으로 fade
- 종양학 분자진단은 임상 가이드라인 확대(NCCN, ASCO)로 5년 high growth 후 mature
- ASP는 CMS LCD 가격 안정 가정 (Base: +2%, Bear: 동결, Bull: +4%)

**Hereditary**:
- Ambry 통합으로 5년 strong volume growth 후 일반 hereditary 검사처럼 둔화
- ASP는 보험사 압박 (Bear -2%/year)이 base case의 worst risk

**Data Licensing**:
- 제약사 RWE 수요 강세 (FDA RWE 가이드라인, EMA 정책)
- NRR 110% (Base)는 SaaS top-quartile 수준, Tempus 데이터 자산 우위 반영
- 상위 5개 pharma 고객 의존 — 1개 이탈 시 매출 -10~15% 충격

**AI Applications**:
- Tempus One(LLM clinical assistant), Lens(image AI) 신제품 ramp
- Base $66M → Y5 $501M은 GPT clinical 시장 분석 비교
- Bull은 cap 필요 (위에서 조정)

---

## Segment 합 ↔ 보고 매출 reconcile

Base year 2025 organic check:
- BU base sum: 380 + 165 + 40 + 250 + 66 = **$901M** ✓
- inputs.yaml organic_total: $901M ✓
- 일치

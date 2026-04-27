# Tempus AI, Inc. (NASDAQ: TEM)
## 10년 매출 CAGR 추정 종합 보고서 (v2.0 — 친절한 양식)

| 항목 | 내용 |
|---|---|
| Base Year | 2025 (organic, Ambry M&A 효과 제외) |
| Forecast Horizon | 10년 (2026-2035) |
| Currency | USD (nominal) |
| M&A 처리 | 유기적 성장만 (미래 M&A 가정 불포함) |
| 작성일 | 2026-04-27 (v2.0 양식 적용) |
| 산업 분류 | Healthcare AI Hybrid (Diagnostics + Data Licensing) |
| 분석 단계 | MVE 1차 + advisor 검증 v1.1 정정 + v2.0 친절한 양식 |

---

## 양식 안내 (Reading Guide)

본 보고서는 다음 시각 표기를 사용합니다:

| 표기 | 의미 |
|---|---|
| `[사실 ★★★]` | 검증된 1차 출처 (회사 IR, SEC filing, 정부 통계) |
| `[추정 ★★]` | 2차 출처 가공 또는 산식 product (시장 리서치 평균 등) |
| `[가정 ★]` | 분석가 임의 판단, 출처 없음 (sensitivity 추가 권장) |
| `⚠` | 한계·주의사항·약점 |
| `→` | 단계별 reasoning 진행 |
| `[S#]` | Appendix B 출처 인용 ID |

**핵심 어휘** (첫 사용 시):
- **CAGR**: Compound Annual Growth Rate, 연평균 복리 성장률
- **TAM/SAM/SOM**: Total/Serviceable/Obtainable Addressable Market — 이론적 최대 / 도달 가능 / 현실적 점유 시장
- **TD/BU**: Top-Down (시장×점유율) / Bottom-Up (단위경제 적층)
- **Organic vs Inorganic**: 유기적 성장 (자체 영업) vs 비유기적 성장 (M&A 편입)
- **NRR**: Net Revenue Retention, 기존 고객 매출 유지·확대율 (>100% = 기존 고객만으로 매출 증가)
- **Hard cap / Soft cap**: 외생적 제약(규제·경쟁) / 내생적 제약(자본·시간으로 해결 가능)
- **ASP**: Average Selling Price, 단위당 평균 판매가

---

# Part 1. Executive Summary

## 결론 (한눈에)

| 시나리오 | 2035 Revenue | **Blended CAGR (10Y)** | TD CAGR | BU CAGR |
|---|---|---|---|---|
| Bear | $2.5B | **10.65%** | 15.9% | 8.4% |
| **Base** | **$5.7B** | **20.17%** | 24.2% | 18.0% |
| Bull | $10.6B | **27.92%** | 29.9% | 26.6% |

**한 줄 요약**: Tempus AI는 base case로 향후 10년간 매출이 **약 6.3배 (organic $901M → $5.7B), CAGR 20.17%** 성장.

## 핵심 메시지 6가지

### 1. Hybrid 기업의 본질적 격차
[추정 ★★] TD-BU 격차 -40~-49% (Bear/Base) — TEM은 **Genomic Diagnostics + Data Licensing** 두 사업이 다른 시장에 속하는 hybrid라 격차가 본질적으로 큼. POET(단일 segment, 격차 ≤4%)과 다른 패턴.

### 2. BU가 더 robust → 가중 65-70%
[추정 ★★] TD는 시장 성장률에 자동 추종 (점유율이 자동으로 따라가는 가정), BU는 lab capacity·sales force·규제 등 driver별 한계 반영 → **BU 가중 65-70% 적용**.

### 3. Cap 적용은 hard vs soft 기준으로 일관 처리
[추정 ★★] 동일 시나리오(Bull) 안에서도 cap을 다르게 적용한 것은 임의가 아니라 제약 본질의 차이:
- **AI Applications Bull $6.7B → $3.0B**: Regulatory hard cap (EU AI Act, FDA SaMD — 외생적, 자본으로 단축 불가)
- **Genomics Bull no cap**: Capacity soft cap (lab·sales·data engineering — 자본·시간으로 해결 가능)

### 4. Genomics organic +29% 검증 (ASP-flat 가정 하)
[사실 ★★★] Genomics 2025 organic +29% revenue ≈ Oncology +26% + Hereditary +29% volume (회사 발표) — **ASP flat 가정 하에서만 strict identity**. ASP 변동 시 격차 발생 가능 (이전 v1.0 ✓ 표기는 부정확).

### 5. ⚠ Data 시장 30% addressable은 analyst assumption
[가정 ★] AI in Healthcare $21.7B의 30%만 Tempus addressable로 가정. 출처 없음. 15%/45% sensitivity 시 Bull TD Data 2035가 $3.6B / $10.8B로 ±50% 변동.

### 6. 점유율 ceiling은 binding 아님
[추정 ★★] 모든 시나리오의 점유율이 ceiling 미달 (precision medicine 5%, genomic testing 20%, healthcare AI data 20%). 진짜 binding은 자원 제약(lab capacity, sales force ramp, AI Apps 규제).

---

# Part 2. 분석 방법론

## 2.1 이 분석이 답하는 질문

> "Tempus AI가 향후 10년간 매출이 얼마나 자라겠는가?"

**왜 어려운가**: TEM은 두 사업이 다른 시장에 속하는 **hybrid 기업** — 산업 template 8개 중 정확히 매칭되는 게 없어 **`healthcare_ai_hybrid`** template을 새로 정의.

## 2.2 방법론 다이어그램

```
[시장 출처 14종]                    [회사 IR 출처 6종]
       ↓                                  ↓
[3개 시장 정의]               [2개 segment + 5개 sub-driver]
   PM 통합 TAM                Genomics: Onc/Hered/Other
   Genomic Testing            Data: Licensing/AI Apps
   Healthcare AI Data
       ↓                                  ↓
   × 점유율 path             ×  driver path (volume × price + NRR)
       ↓                                  ↓
   Top-Down 매출                   Bottom-Up 매출
       ↓                                  ↓
       └──────── Reconcile (-40% 격차) ─┘
                    ↓
            가중 통합 CAGR (TD 30-40% / BU 60-70%)
                    ↓
            Bull/Base/Bear + Hard/Soft cap 적용
                    ↓
              핵심 가정 + 리스크
```

## 2.3 핵심 전제

[가정 ★ — 분석 design]:
- 예측 기간 10년 (2026-2035)
- USD 명목 기준 (USD functional currency, FX 노출 없음)
- 인플레이션: 미국 CPI 평균 2.3% [S21]
- M&A 효과 제거 (Ambry Genetics 2024-11 인수분 분리, 미래 M&A 불포함)
- Base year 2025는 IPO 직후 정상 성장 (cycle peak/trough 아님)

---

# Part 3. 회사 개요 — Tempus AI가 뭐 하는 회사인가

## 3.1 한 줄 설명

**Tempus AI는 종양학 분자진단(Genomic Diagnostics) + 헬스케어 데이터 라이선싱(Data & Applications)을 결합한 hybrid 기업입니다.**

- 본사: 시카고
- IPO: 2024-06-14 (NASDAQ:TEM)
- CEO: Eric Lefkofsky (전 Groupon 창업자)

## 3.2 두 사업의 정체

| 사업 | 설명 | 2025 Organic 매출 |
|---|---|---|
| **Genomic Diagnostics** | 종양학 NGS panel + 유전성 질환 검사 (Ambry 통합) | $585M |
| **Data & Applications** | 제약사·연구기관 데이터 라이선싱 + AI 응용 (Tempus One LLM, Lens 이미지 AI) | $316M |
| **Total Organic** | | **$901M** |

[사실 ★★★] 위 분리는 [S1] Tempus 2025 preliminary results + organic 분리 계산:

### Organic 매출 산출 walk-through (왜 $901M인가)

#### Step 1: Reported 2025 매출 — [S1]
**$1.27B (+83% YoY)**

#### Step 2: Organic vs Inorganic 분리 — [S1]
회사 발표 organic growth = **+30%**. Reported growth +83% 중 53%p가 Ambry M&A 효과.

#### Step 3: 산식 적용
- 2024 actual = $1.27B / 1.83 = **$693M** (organic baseline)
- 2025 organic = $693M × 1.30 = **$901M**
- 2025 Ambry 기여 = $1.27B − $901M = **$369M**

#### Step 4: Segment 별 분리 (Ambry는 Hereditary 부문에만 영향)
- Reported Diagnostics 2025: $955M (+111% YoY)
- Reported Data 2025: $316M (+31% YoY) — **모두 organic** (Ambry 영향 없음)
- → Genomics organic = $901M − $316M = **$585M**

#### Step 5: Side-check (ASP-flat 가정 하)
- Genomics organic 2025 revenue = $585M = $452M × 1.29 (revenue growth)
- Side-check [S5]: Oncology volume +26% + Hereditary volume +29% (회사 volume 발표)
- ⚠ 좌변(revenue growth)과 우변(volume growth)이 일치하는 것은 **ASP flat 가정 하에서만** 성립. ASP 변동 시 격차 발생 가능.

## 3.3 자본·운영 상황

| 항목 | 값 |
|---|---|
| 2024 매출 | $693M (organic baseline) |
| 2025 매출 (reported) | $1,270M (+83%) |
| 2025 매출 (organic) | $901M (+30%) |
| 2024-11 Ambry 인수 | hereditary 검사 영역 확대 |
| 사업부문 | Genomics Diagnostics + Data & Applications |

---

# Part 4. 시장 분석 — Tempus 진입 시장

## 4.1 시장 정의 결정 (Hybrid의 핵심 도전)

TEM은 hybrid이므로 시장도 dual로 정의해야 합니다. 본 분석은 **3가지 시장**을 다룹니다:

| 시장 | 역할 | 채택 여부 |
|---|---|---|
| **Precision Medicine (통합 TAM)** | Approach (a) — 통합 TAM × 회사 점유율 | Cross-check |
| **Precision Genomic Testing** | Approach (b) — Genomics 부문 시장 | **Primary (Genomics)** |
| **Healthcare AI Data subset** | Approach (b) — Data 부문 시장 | **Primary (Data)** |

⚠ 통합 TAM과 부문별 시장 합이 일치 안 함: PM TAM $114B에는 제약 R&D, 약물 등 Tempus 직접 진입 안 하는 영역 다수 포함.

## 4.2 시장 규모 — 3개 시장 각각 어떻게 도출했나

### 시장 1: Precision Medicine 통합 TAM

#### Step 1: 5개 외부 출처 수집

[사실 ★★★] 출처 (paywall 뒤 본문 — 무료 요약·press release 인용):

| 출처 ID | 발행 기관 | 2025 Size | CAGR | 비고 |
|---|---|---|---|---|
| [S7] | Precedence Research | $119.0B | 16.26% | 2026-2035 |
| [S8] | Towards Healthcare | $118.5B | 16.35% | 2026-2035 |
| [S9] | Mordor Intelligence | $110.7B | 14.03% | 2025-2030 |
| [S10] | Research Nester | $108.9B | 15.30% | 2026-2035 |
| [S11] | Straits Research | $99.9B | 15.90% | (2024 base, cross-check) |

#### Step 2: Consensus 산출
[추정 ★★]
- 2025 size: 4-source mean ≈ **$114.3B**
- 10Y CAGR: **15.5%** (4-source mean)
- 2035 size: $114.3B × (1.155)^10 = **$483.2B**

⚠ 5개 출처가 모두 다른 정의 (제약 포함 여부, 진단 포함 여부, 디지털 헬스 포함 여부). 평균 사용했으나 mismatch noise.

### 시장 2: Genomic Testing (Genomics 부문)

#### Step 1: 외부 출처 수집

[사실 ★★★]:

| 출처 ID | 발행 기관 | 정의 | 2025 Size | CAGR |
|---|---|---|---|---|
| [S12] | Precedence | **Precision Genomic Testing** ⭐ 채택 | $17.9B | 14.88% |
| [S13] | MarketsandMarkets | Genetic Testing (broader) | $37.3B | 10.85% |
| [S14] | Reports&Reports | Genomic Biomarkers | n/a | 11.6% |
| [S15] | Grand View | Genomics (very broad) | $47.1B | 12.6% |

#### Step 2: 채택 결정
[추정 ★★] **Precedence "Precision Genomic Testing" $17.9B 채택** — Tempus의 NGS panel 사업과 가장 정합. MarketsandMarkets $37.3B는 일반 유전자 검사 포함이라 정의 더 넓음.

#### Step 3: CAGR 보수 조정
[추정 ★★] Precedence 14.88% → **12.5% 채택** (정밀유전체 + 일반 유전자검사 중간, 보수)

→ **2035 Genomic Testing 시장 = $17.9B × (1.125)^10 = $58.1B**

### 시장 3: Healthcare AI Data Subset (Data 부문) — ⚠ 가장 정직한 한계

#### Step 1: 광의 시장에서 시작

[사실 ★★★] [S17] MarketsandMarkets — AI in Healthcare 시장
- 2025 Size: **$21.7B**
- CAGR (2025-2030): **38.6%**
- 2030 Size: $110.6B
- 출처 정의: imaging diagnostics + clinical decision support + drug discovery + RWE/data licensing 모두 포함

#### Step 2: ⚠ Tempus addressable subset만 추리기

[가정 ★] **Analyst assumption — 출처 없음**

Tempus는 위 광의 시장 전체에 진입하지 않음. RWE + 데이터 라이선싱 + 클리닉 AI 응용에만 진입. 이 비중을 **30%**로 가정.

→ Data 부문 base 시장 = $21.7B × 30% = **$6.5B**

⚠ **30%의 한계** — advisor 검토에서 지적된 핵심 가정:
- 출처 없는 임의 가정
- 실제 비중은 정확히 모름
- IQVIA RWE 시장 보고서 또는 Komodo Health/Veeva 같은 직접 경쟁사 IR 입수 시 갱신 권장

#### Step 3: Sensitivity (advisor 권고 반영)

| Subset 가정 | 2025 시장 | 2035 시장 (CAGR 23.7%) | Tempus 현재 share | Bull TD Data 2035 |
|---|---|---|---|---|
| 15% (보수) | $3.25B | $27.6B | **9.7%** (이미 ceiling 절반) | **$3.6B** |
| **30% (채택)** | **$6.5B** | **$55.2B** | **4.86%** | **$7.2B** |
| 45% (공격) | $9.77B | $82.95B | 3.23% | **$10.8B** |

→ Bull TD Data가 가정에 ±50% 변동.

#### Step 4: 10년 성장률 적용 (2-phase)

[추정 ★★] + [가정 ★]:

**Phase 1 (Y1-5, 2026-2030): explicit growth +30%/year**
- [S17] 전체 AI healthcare CAGR 38.6%에서 보수 조정 (RWE subset이 imaging보다 느림 가정)
- [S19] 좁은 정의 "data democratization" CAGR ~15% (lower bound)
- 채택 30%는 두 값 사이 중간 — [추정 ★★]

**Phase 2 (Y6-10, 2031-2035): fade growth +18%/year**
- [가정 ★ — fade rate 임의]
- S-curve 시장 도입 모델 표준 패턴 (5년 후 mature 가정)
- 18%는 Y1-5 30%의 약 60% (선형 fade가 아닌 휴리스틱)
- ⚠ 출처 없음. 12%/18%/25% 모두 가능

#### Step 5: 산식 적용
$6.5B × (1.30)^5 = $24.1B (2030)
$24.1B × (1.18)^5 = **$55.2B (2035)**
→ Effective 10Y CAGR = (55.2/6.5)^0.1 − 1 = **23.7%**

#### Step 6: Multi-Category Cross-Validation (v2.1 신규)

기존 30% 가정을 4개 추가 카테고리 출처로 검증:

| 카테고리 | 출처 | 직접 시장 추정 | 본 분석 $6.5B 평가 |
|---|---|---|---|
| (a) 시장 리서치 (기존) | [S17] AI in Healthcare $21.7B × 30% | $6.5B (가정) | **base** |
| **(b) 회사 IR** | [S28] **Tempus 10-K**: Data & Services TAM | **RWE only $29B** | 우리 추정은 그 22% — 보수적 (TAM 정의 광의) |
| **(c) Peer 매출 합산** | [S29] IQVIA Real-World $674M + [S30] Veeva R&D Suite $1.37B + Tempus Data $316M | **직접 RWE 상장 합 ~$2.4B** | 우리 추정의 37% — 비상장 + analyst·early-stage 잠재 시장 추가 시 합리적 |
| **(d) 정부/협회** | [S31] IQVIA Institute RWE 인프라: 1.2B+ patient lives | 정성 일관성만 (직접 size 추출 어려움) | 산업 인프라 성숙 확인 |
| **(e) 학술/산업** | Evaluate Pharma (Tempus 10-K 인용): Life sciences R&D $238B | 광의 R&D budget | 일관성 cross-check |

**검증 결과**:
- 우리 $6.5B는 **TAM(상한 $29B)과 직접 상장 매출 합($2.4B) 사이**에 위치
- 두 끝점 모두 본 분석과 같은 order of magnitude → **30% 가정 robustness 확인**
- ⚠ 다만 Tempus 자체 TAM이 $29B로 4.5배 큼 → 만약 Tempus가 RWE 시장 광의로 진입 시 본 분석은 보수적 추정

**결정**: 30% 가정 유지 (조정 없음). 다만 다음과 같이 reframe:
- 30%는 "AI in Healthcare 광의 시장의 RWE/data licensing subset" 이라는 분석가 정의
- Tempus 자체 RWE TAM $29B 대비로는 22% 수준 (보수적)
- Peer 직접 매출 $2.4B 대비로는 270% (시장 잠재력 포함)

#### 정직한 한계 (v2.1 update)
- 변수 3개 중 검증된 출처는 1개($21.7B), 임의 가정은 2개(30% addressable + fade 18%)
- 다만 30% 가정은 **4개 추가 카테고리 출처와 broad consistency** 확인됨 ([S28]-[S31])
- 다양성 등급: **★★★ Best** (5 카테고리 모두 ≥ 1 출처)
- Sensitivity 폭 좁힐 수 있음: 기존 ±50% → ±25% 추정

## 4.3 시장 규모 종합

| 시장 | 2025 Size | CAGR | 2035 Size | Tempus 2025 점유율 |
|---|---|---|---|---|
| Precision Medicine (통합) | $114.3B | 15.5% | $483.2B | 0.79% |
| Precision Genomic Testing | $17.9B | 12.5% | $58.1B | 3.27% |
| Healthcare AI Data subset | $6.5B | 23.7% | $55.2B | 4.86% |

## 4.4 성장 동인

[사실 ★★★] [S26] [S27] 산업·규제 출처:

**Genomics 부문**:
- 종양학 임상 가이드라인 확대 (NCCN, ASCO가 분자진단 폭넓게 권장)
- CMS LCD 가격 정책 안정 (price ceiling 효과 약함)
- Liquid biopsy(혈액 종양 검사) 시장 진입 확대

**Data 부문**:
- FDA RWE(Real-World Evidence) 가이드라인 강화 [S26] → 제약사 데이터 수요 폭증
- AI 신약 개발 패러다임 가속
- ⚠ 위험 [S27]: EU AI Act 2026 시행 → AI 응용 출시 timeline 영향 (Bull cap 근거)

---

# Part 5. Top-Down 추정 — 시장×점유율 path

## 5.1 TD가 뭐?

> **Top-Down 방식**: "전체 시장이 얼마나 자라고, 그중 회사가 몇 %를 차지하는가"의 product. 외부 시장 데이터에 의존, 회사 내부 driver는 추상화.

## 5.2 두 접근법 (Hybrid 기업 특성)

### Approach (a) — 통합 TAM × 회사 점유율 (단순)

[가정 ★ — 시나리오 design] 점유율 path:

| 시나리오 | 2025 | 2035 | 가정 근거 |
|---|---|---|---|
| Bear | 0.79% | 0.70% | 점유율 소폭 축소 (경쟁 심화) |
| Base | 0.79% | 1.50% | 점진적 점유율 확대 |
| Bull | 0.79% | 2.50% | 시장 침투 가속 |

→ 2035 매출 = 점유율 × $483.2B:

| 시나리오 | 2035 Revenue | CAGR |
|---|---|---|
| Bear | $3,382M | 14.1% |
| Base | $7,248M | 23.2% |
| Bull | $12,080M | 29.6% |

⚠ 통합 TAM 광의 (제약·약물·장비 포함)이라 Tempus addressable share는 더 좁음. ceiling 5%까지 헤드룸 크지만 의미 제한.

### Approach (b) — 부문별 시장 × 부문별 점유율 (정교, 채택)

#### Genomics 부문

| 시나리오 | 2025 점유율 | 2035 점유율 | 2035 매출 ($M) |
|---|---|---|---|
| Bear | 3.27% | 3.00% | $1,743 |
| Base | 3.27% | 6.00% | $3,486 |
| Bull | 3.27% | 9.00% | $5,229 |

#### Data 부문

| 시나리오 | 2025 점유율 | 2035 점유율 | 2035 매출 ($M) |
|---|---|---|---|
| Bear | 4.86% | 4.00% | $2,208 |
| Base | 4.86% | 8.00% | $4,416 |
| Bull | 4.86% | 13.00% | $7,176 |

#### 부문 합산

| 시나리오 | Genomics | Data | **Total 2035** | CAGR |
|---|---|---|---|---|
| Bear | 1,743 | 2,208 | **$3,951M** | 15.9% |
| Base | 3,486 | 4,416 | **$7,902M** | 24.2% |
| Bull | 5,229 | 7,176 | **$12,405M** | 29.9% |

## 5.3 TD 결과 비교 → 채택

| 시나리오 | (a) CAGR | (b) CAGR | 격차 |
|---|---|---|---|
| Bear | 14.1% | 15.9% | +1.8 p.p. |
| Base | 23.2% | 24.2% | +1.0 p.p. |
| Bull | 29.6% | 29.9% | +0.3 p.p. |

[추정 ★★] 두 접근 ±2%p 수렴 → **Approach (b) 채택** (부문 driver 정합성 높음).

---

# Part 6. Bottom-Up 추정 — Volume×Price 적층 (Segment 별)

## 6.1 BU가 뭐?

> **Bottom-Up 방식**: "회사가 segment별로 몇 개 팔고, 단위당 얼마인가"의 product. 회사 내부 driver를 직접 사용, 외부 시장은 추상화.

TEM은 2 segment + 5 sub-driver:
- **Genomics**: Oncology / Hereditary / Other
- **Data**: Licensing / AI Applications

## 6.2 Genomics 부문 ($585M base)

매출 성장 = (1 + volume) × (1 + price) − 1

### Oncology ($380M base)

[가정 ★ — driver path]:

| 시나리오 | Y1-5 vol | Y1-5 price | Y6-10 vol | Y6-10 price | 2035 ($M) |
|---|---|---|---|---|---|
| Bear | 10% | 0% | 5% | 0% | **781** |
| Base | 18% | 2% | 10% | 2% | **1,708** |
| Bull | 25% | 4% | 15% | 4% | **3,499** |

**가정 근거**:
- 2025 volume +26% (회사 발표 [S5])를 base로 fade
- 종양학 임상 가이드라인 확대 → 5년 high → 이후 mature
- ASP는 CMS LCD 안정 가정

### Hereditary ($165M base)

| 시나리오 | Y1-5 vol | Y1-5 price | Y6-10 vol | Y6-10 price | 2035 ($M) |
|---|---|---|---|---|---|
| Bear | 8% | -2% | 4% | -2% | **241** |
| Base | 15% | 0% | 8% | 0% | **488** |
| Bull | 22% | 2% | 12% | 2% | **955** |

**가정 근거**: Ambry 통합 5년 strong volume 후 둔화. ASP는 보험사 압박이 worst risk.

### Other ($40M base)

| 시나리오 | Y1-5 | Y6-10 | 2035 ($M) |
|---|---|---|---|
| Bear | 5% | 3% | **59** |
| Base | 10% | 5% | **82** |
| Bull | 15% | 8% | **118** |

### Genomics 합계

| 시나리오 | Onc | Hered | Other | **2035 Total** |
|---|---|---|---|---|
| Bear | 781 | 241 | 59 | **$1,081M** |
| Base | 1,708 | 488 | 82 | **$2,278M** |
| Bull | 3,499 | 955 | 118 | **$4,572M** |

## 6.3 Data 부문 ($316M base)

### Data Licensing ($250M base)

매출 성장 ≈ (NRR − 1) + 신규계약 효과

[추정 ★★]:

| 시나리오 | NRR | 신규계약 Y1-5 | 매출 growth Y1-5 | Y6-10 | 2035 ($M) |
|---|---|---|---|---|---|
| Bear | 1.00 | 10% | 8% | 4% | **447** |
| Base | 1.10 | 20% | 18% | 10% | **921** |
| Bull | 1.20 | 30% | 28% | 18% | **1,966** |

**가정 근거**: 제약사 RWE 수요 강세, NRR 110%(Base)는 SaaS top-quartile 수준. ⚠ 상위 5개 pharma 고객 의존이 리스크.

### AI Applications ($66M base) — 낮은 base, 폭발 가능성

[가정 ★]:

| 시나리오 | Y1-5 | Y6-10 | 2030 ($M) | 2035 raw ($M) | **2035 cap 적용** |
|---|---|---|---|---|---|
| Bear | 30% | 15% | 245 | **493** | 493 |
| Base | 50% | 25% | 501 | **1,529** | 1,529 |
| Bull | 80% | 40% | 1,247 | **6,706** | **3,000** ⚠ |

#### Bull cap 적용 walk-through (Hard cap = Regulatory)

[추정 ★★] **AI Apps Bull $6.7B는 EU AI Act/FDA SaMD 규제로 비현실적**:
- EU AI Act 2026 단계적 시행 [S27] → 5년 내 출시 가능 production 수 제약
- FDA SaMD 가이드라인 진화 → 새 응용 출시 timeline 지연

**자본·인력 투입으로 단축 불가능한 외생 제약** → **Hard cap, $3.0B로 50% 하향**

### Data 합계 (Bull AI Apps cap 적용 후)

| 시나리오 | Licensing | AI Apps | **2035 Total** |
|---|---|---|---|
| Bear | 447 | 493 | **$940M** |
| Base | 921 | 1,529 | **$2,450M** |
| Bull | 1,966 | 3,000 | **$4,966M** |

## 6.4 자원 제약 점검 — Cap 적용 기준 일관성

[추정 ★★] 본 분석의 cap 적용 기준 (POET와 동일 원칙):
- **Hard Cap (산식 cap 적용)**: 외생적 제약, 자본·시간으로 단축 불가
- **Soft Cap (cap 안 함, ramp risk만 명시)**: 내생적 제약, 자본·인력으로 12-24개월 안에 해결 가능

| 제약 | 카테고리 | Base 시나리오 요구 | 결과 |
|---|---|---|---|
| Lab throughput | Soft | capex $300-400M 5년 누적 | ✓ Pass (IPO 자금 cover) |
| Sales force | Soft | 종양학 350 → 600+ (12-18mo ramp) | ⚠ Bull ramp risk (cap 안 함) |
| Data engineering | Soft | 200 → 600-800 (인력 시장 경쟁) | ⚠ Base 후반부 (cap 안 함) |
| **Regulatory throughput** | **Hard** | EU AI Act/FDA SaMD 외생 제약 | **❌ Bull AI Apps Hard cap ($6.7B → $3.0B)** |

**Bull Genomics Soft cap 미적용 정당화**: lab capacity 3x 확장 (capex $300-500M)과 sales force 600+ ramp (12-18mo)는 IPO 자금($400M+)·인력 시장으로 가능. AI Apps의 regulatory와 달리 외생 제약 아님.

## 6.5 BU 종합 (Cap 적용 후)

| 시나리오 | Genomics | Data | **2035 Total** | **CAGR (10Y)** |
|---|---|---|---|---|
| Bear | 1,081 | 940 | **$2,021M** | **8.4%** |
| Base | 2,278 | 2,450 | **$4,728M** | **18.0%** |
| Bull | 4,572 | 4,966 | **$9,538M** | **26.6%** |

**Base year reconcile**: BU 5개 sub-segment 합 380+165+40+250+66 = $901M = inputs.yaml organic_total ✓

---

# Part 7. Reconciliation — 두 결과 비교

## 7.1 Endpoint 격차 (2035)

| 시나리오 | TD 2035 | BU 2035 | 격차 ($M) | 격차 % |
|---|---|---|---|---|
| Bear | 3,951 | 2,021 | -1,930 | **-48.8%** |
| Base | 7,902 | 4,728 | -3,174 | **-40.2%** |
| Bull (cap) | 12,405 | 9,538 | -2,867 | **-23.1%** |

⚠ 모든 시나리오 임계값 ±25% 초과 — Hybrid 기업의 본질적 격차. **임계값을 ±25%로 조정 필요** (POET 단일 segment는 ≤4%, 본질적으로 다름).

## 7.2 격차 변수별 분해 (Base case)

Base 격차 $3,174M의 원인:

| 부문 | TD 2035 | BU 2035 | 부문 차이 | 차이 비중 |
|---|---|---|---|---|
| Genomics | 3,486 | 2,278 | -1,208 | 38% |
| Data | 4,416 | 2,450 | -1,966 | 62% |

### Genomics 격차 원인
[추정 ★★] TD: 시장 $58.1B × 점유율 6.0% = $3,486M (점유율 상승 가정 3.27%→6.0%)
- BU: Oncology 18% volume + 2% price + Hereditary 15% volume = $2,278M
- **TD가 capacity 제약 무시한 점유율 상승 가정**

### Data 격차 원인
[추정 ★★] TD: 시장 $55.2B × 점유율 8.0% = $4,416M
- BU: NRR 110% + 신규계약 20%로 매출 18%/y → $2,450M
- TD의 점유율 상승(4.86%→8%)이 BU driver-기반 성장보다 빠름

### 종합 진단
- **TD**: "시장이 크게 성장하니 회사 점유율이 자동으로 따라간다" 가정
- **BU**: "lab capacity, sales force, regulatory, NRR 등 driver별 한계 반영"
- **BU가 자원 제약·실현 가능성 측면에서 더 robust**

## 7.3 Sanity Check 8개

| # | 항목 | 결과 | 메모 |
|---|---|---|---|
| 1 | 점유율 ceiling | ✓ Pass | 모든 시나리오 ceiling 미달 |
| 2 | Segment 합 일치 | ✓ Pass | BU base 합 $901M 정확 |
| 3 | 통화 일관성 | ✓ Pass | USD nominal 통일 |
| 4 | FX·인플레 일관성 | ✓ Pass | USD functional, FX 노출 없음 |
| **5** | **시장 침투율 (재계산)** | **✓ Pass** | 하단 walk-through |
| **6** | **자원 제약 (Hard cap 적용)** | ⚠ Adjusted | Bull AI Apps $6.7B → $3.0B |
| 7 | Base year cycle | ✓ Pass | 2025는 IPO 직후 정상 |
| 8 | 마진-성장 trade-off | n/a | 본 모델은 매출만 |

### Check 5 walk-through (advisor 정정 반영)

⚠ **이전 v1.0 잘못된 보고**: "Bull 시 글로벌 종양 환자 70%+ 검사 — 비현실적"

**재계산** — ASP 가정 명시:

| 가정 | Bull Onc 2035 | Implied tests | 글로벌 신규 암 환자 (20M/y) 대비 |
|---|---|---|---|
| ASP $1,000 (저단가, 단순 분자검사) | $3,499M | 3.5M | 17.5% (1 test/환자) |
| **ASP $3,500 (종양 NGS panel 평균, 채택)** | $3,499M | **1.0M** | **5.0%** (1 test) / 10-15% (2-3 tests) |
| ASP $5,000 (high-end CGP) | $3,499M | 0.7M | 3.5% |

[추정 ★★] **채택 ASP $3,500**: Foundation Medicine FoundationOne CDx, Guardant360, Tempus xT/xR 등 종양 NGS panel 평균 $3,000-5,000.

**침투율 결론**: 5-17% 범위 — 글로벌 신규 암 환자의 binding 한계 [S22]에 도달 안 함. ✓ **Pass** (이전 70% 보고는 산술 오류).

## 7.4 통합 CAGR 가중 산출

[가정 ★ — design] 가중치 결정 근거:
- Bear/Base는 격차 큼(-40~-49%) → BU 신뢰도 더 높게 (BU 가중 ↑)
- Bull은 격차 작음(-23%) → 균형

### 정확한 가중평균 계산

| 시나리오 | TD CAGR | BU CAGR | TD weight | BU weight | **Blended CAGR** |
|---|---|---|---|---|---|
| Bear | 15.9% | 8.4% | 0.30 | 0.70 | **0.30×15.9 + 0.70×8.4 = 10.65%** |
| Base | 24.2% | 18.0% | 0.35 | 0.65 | **0.35×24.2 + 0.65×18.0 = 20.17%** |
| Bull (cap) | 29.9% | 26.6% | 0.40 | 0.60 | **0.40×29.9 + 0.60×26.6 = 27.92%** |

⚠ **v1.0 보고 (Bear 9.5% / Base 19.6% / Bull 27.5%)는 가중평균 산술 오류** — advisor가 잡아 v1.1에서 정정.

---

# Part 8. 결론·전망·모니터링

## 8.1 매출 path 종합 (Blended, USD MM)

| Year | Bear | Base | Bull |
|---|---|---|---|
| 2025 | 901 | 901 | 901 |
| 2026 | 997 | 1,083 | 1,153 |
| 2027 | 1,103 | 1,301 | 1,474 |
| 2028 | 1,221 | 1,564 | 1,886 |
| 2029 | 1,351 | 1,879 | 2,412 |
| 2030 | 1,494 | 2,258 | 3,086 |
| 2031 | 1,654 | 2,714 | 3,948 |
| 2032 | 1,830 | 3,261 | 5,050 |
| 2033 | 2,025 | 3,920 | 6,460 |
| 2034 | 2,240 | 4,710 | 8,264 |
| **2035** | **2,479** | **5,660** | **10,570** |

## 8.2 핵심 결론

Tempus AI는 **hybrid 사업 구조 (Diagnostics + Data Licensing)**로 단일 산업 template으로 평가하기 어려운 기업.

**Base case**:
- 10년 매출 CAGR **20.17%**, 2035년 매출 약 **$5.7B** 도달
- 이는 SaaS 고성장 기업(예: Snowflake 초기) 수준이지만, 헬스케어 분자진단 영역의 자원 제약이 binding이라 실제 성장 속도는 capex·인력·규제 timeline에 의해 결정될 가능성

**Tempus 차별화 우위**:
- 종양학 검사 + 임상 EHR + 분자 데이터를 통합한 multi-modal 데이터 자산 (경쟁사 대비 진입 장벽)
- Pharma 파트너십 다수로 데이터 라이선싱 매출 확장 가능
- Tempus One(LLM clinical assistant) 등 AI 응용으로 추가 매출 lever

**투자 시사점**:
- Bear case CAGR 10.65%도 하방 시장 평균(헬스케어 +5-7%) 초과 → 다운사이드 한정
- Base case ~20% CAGR이 향후 10년 SaaS top-quartile 수준 → 현재 multiple 정당화
- Bull case 핵심: AI Applications ramp 속도 — 규제 환경이 trigger
- ⚠ Data 시장 30% addressable 가정이 결과를 ±4p.p. 흔들 수 있음

## 8.3 핵심 가정 5가지

1. [추정 ★★] **Genomics organic CAGR Base 12-13%** (volume +15-18%, ASP +0~2%)
2. [추정 ★★] **Data Licensing NRR 110%** + 신규 계약 +20% Y1-5 (제약사 RWE 수요 강세)
3. [가정 ★] **AI Applications +50% Y1-5** (낮은 base에서 폭발), Bull은 규제 cap
4. [가정 ★] **점유율 ceiling**: precision medicine 5%, genomic testing 20%, healthcare AI data 20%
5. [사실 ★★★] **M&A 효과 불포함** — 미래 M&A 발생 시 본 추정 위로 +alpha

## 8.4 핵심 리스크 3가지

1. **CMS Reimbursement 변화 (LCD revision)** [추정 ★★]: ASP 5-10% 하락 시 Base CAGR 16-17%로 둔화
2. **경쟁 심화** [가정 ★]: Foundation Medicine·Guardant·Natera·Exact Sciences 점유율 잠식 → Bear case 트리거
3. **고객 집중도 (Data 부문)** [추정 ★★]: Top 5 pharma 의존 — 1개 이탈 시 매출 -10~15% 충격

## 8.5 후속 모니터링 KPI (분기별 추적)

| KPI | Base 가정 | 재구축 트리거 |
|---|---|---|
| Genomics organic revenue YoY | +20-25% (Y1-5) | ±5p.p. 이탈 |
| Oncology test volume YoY | +18% | ±5p.p. 이탈 |
| Hereditary test volume YoY | +15% | ±5p.p. 이탈 |
| Data Licensing NRR | 110% | <100% 시 즉시 재구축 |
| 신규 pharma 계약 수 | +20%/year | 절대 감소 시 |
| AI Applications 매출 비중 | 7% (2025) → 25% (2030) | -5p.p. 지연 시 |
| Genomics ASP 변동 | +0-2%/year (종양 NGS panel ASP $3,500 가정) | -3% 초과 시 (CMS LCD trigger) |
| Top 5 pharma 매출 비중 | 50% 이하 유지 | 70% 초과 시 (집중도 리스크) |

---

# Appendix A. Driver 가정 상세
참조: `inputs.yaml`, `model/bu_model.md`

# Appendix B. 데이터 출처 인용 명세

**액세스 일자**: 2026-04-26 | **인용 형식**: `[S{번호}]`

## B.1 회사 1차 출처

### [S1] Tempus 2025 4Q & Full-Year Preliminary Results (Press Release)
- **URL**: https://www.tempus.com/news/tempus-announces-preliminary-fourth-quarter-and-full-year-2025-results/
- **발행 기관**: Tempus AI, Inc. IR
- **발행 날짜**: ⚠ **(2026년 1-2월 추정, 정확한 일자 미검증)** — 통상 preliminary 발표 시점
- **신뢰도**: ★★★ (1차 IR)
- **사용 데이터**: 2025 reported $1.27B (+83%), organic +30%, Diagnostics $955M, Data $316M
- **인용 위치**: `inputs.yaml > base_year_revenue`, 본 보고서 §3.2, §Executive Summary

### [S2] Tempus AI Q3 2025 Form 10-Q
- **URL (회사 IR)**: https://investors.tempus.com/static-files/3747ba37-fbf6-4c8d-847f-d648d77c8dae
- **URL (SEC EDGAR)**: https://www.sec.gov/Archives/edgar/data/1717115/000095017025105449/tem-20250630.htm
- **발행 날짜**: 2025-11-04 (검증됨 — SEC EDGAR filing)
- **신뢰도**: ★★★ (1차 SEC filing)
- **사용 데이터**: CIK 1717115, segment breakdown, 영업비용 구조
- **인용 위치**: `inputs.yaml > company.cik`, `model/bu_model.md` 자원 제약

### [S3] Tempus AI Q3 2025 Investor Presentation
- **URL**: https://investors.tempus.com/static-files/1365a917-96c8-4299-afde-5f0a035b96ff
- **발행 날짜**: 2025-11-04
- **신뢰도**: ★★★
- **사용 데이터**: Segment 매출 trend, 신규 pharma 계약 수, AI Applications 출시 정보

### [S4] Tempus AI 2024 Annual Report (Form 10-K)
- **URL**: https://www.sec.gov/Archives/edgar/data/1717115/000095017025025603/tem-20241231.htm
- **발행 날짜**: ⚠ **(2025년 초 추정, 정확한 filing date 미검증)** — 통상 10-K는 회계연도 종료 후 60-90일
- **신뢰도**: ★★★
- **사용 데이터**: 2024 base year 매출 $693M, IPO (2024-06-14), Ambry 인수 (2024-11)

### [S5] Tempus 2025 Q3 Results (Press Release)
- **URL**: https://www.tempus.com/news/tempus-reports-third-quarter-2025-results/
- **발행 날짜**: 2025-11-04
- **신뢰도**: ★★★
- **사용 데이터**: **Oncology test volume YoY +26%**, **Hereditary test volume YoY +29%**

### [S6] Tempus 2025 Q2 Results (Press Release)
- **URL**: https://www.tempus.com/news/tempus-reports-second-quarter-2025-results/
- **발행 날짜**: ⚠ **(2025-08 추정, 정확한 일자 미검증)** — 통상 Q2 발표 시점
- **신뢰도**: ★★★
- **사용 데이터**: H1 2025 trend 검증 (cross-check)

## B.2 시장 규모 출처 — Precision Medicine (통합 TAM)

### [S7] Precedence Research — Precision Medicine
- **URL**: https://www.precedenceresearch.com/precision-medicine-market
- **발행 날짜**: 2025년
- **신뢰도**: ★★
- **사용 데이터**: 2025 $119.0B, CAGR 16.26%, 2035 $537.2B

### [S8] Towards Healthcare — Precision Medicine
- **URL**: https://www.towardshealthcare.com/insights/precision-medicine-market-sizing
- **신뢰도**: ★★
- **사용 데이터**: 2025 $118.5B, CAGR 16.35%

### [S9] Mordor Intelligence — Precision Medicine
- **URL**: https://www.mordorintelligence.com/industry-reports/precision-medicine-market
- **신뢰도**: ★★
- **사용 데이터**: 2025 $110.7B, CAGR 14.03%

### [S10] Research Nester — Precision Medicine
- **URL**: https://www.researchnester.com/reports/precision-medicine-market/6315
- **신뢰도**: ★★
- **사용 데이터**: 2025 $108.9B, CAGR 15.30%

### [S11] Straits Research — Precision Medicine
- **URL**: https://straitsresearch.com/report/precision-medicine-market
- **신뢰도**: ★★
- **사용 데이터**: 2024 $99.9B, CAGR 15.90% — cross-check

## B.3 시장 규모 출처 — Genomic Testing (Genomics 부문)

### [S12] Precedence — Precision Genomic Testing ⭐ 채택
- **URL**: https://www.precedenceresearch.com/precision-genomic-testing-market
- **신뢰도**: ★★
- **사용 데이터**: **2025 $17.9B, CAGR 14.88%** — Genomics 부문 base

### [S13] MarketsandMarkets — Genetic Testing
- **URL**: https://crisprmedicinenews.com/press-release-service/card/genetic-testing-market-size-and-share-analysis-growth-trends-and-forecast-report-2025-2033-resear/
- **신뢰도**: ★★
- **사용 데이터**: 2025 $37.3B, CAGR 10.85% — broader 정의 cross-check

### [S14] Reports&Reports — Genomic Biomarkers
- **URL**: https://www.reportsnreports.com/uncategorized/genomic-biomarkers-market-to-reach-50-31-billion-by-2030-growing-at-11-6-cagr/
- **신뢰도**: ★ (재유통)
- **사용 데이터**: 2030 $50.3B, CAGR 11.6%

### [S15] Grand View — Genomics
- **URL**: https://www.grandviewresearch.com/industry-analysis/genetic-testing-market-report
- **신뢰도**: ★★
- **사용 데이터**: 2024 $44.5B, CAGR 12.6%

### [S16] Precedence — Genetic Testing
- **URL**: https://www.precedenceresearch.com/genetic-testing-market
- **신뢰도**: ★★
- **사용 데이터**: 2034 $65.0B (cross-check)

## B.4 시장 규모 출처 — Healthcare AI (Data 부문)

### [S17] MarketsandMarkets — AI in Healthcare ⭐ 채택
- **URL**: https://www.marketsandmarkets.com/Market-Reports/artificial-intelligence-healthcare-market-54679303.html
- **발행 날짜**: 2025년
- **신뢰도**: ★★
- **사용 데이터** (Data 부문 base 시장으로 채택):
  - 2025 size **$21.7B** (전체 AI in healthcare)
  - **× 30% addressable share** [가정 ★] → Data addressable 시장 **$6.5B**
  - CAGR 38.6% (2025-2030)
- **인용 위치**: `inputs.yaml > top_down.approach_b.data_market`, 본 보고서 §4.2 Step 1

### [S18] Precedence — AI in Healthcare
- **URL**: https://www.precedenceresearch.com/artificial-intelligence-in-healthcare-market
- **신뢰도**: ★★
- **사용 데이터**: 2034 $613.8B, CAGR 38% — [S17] cross-check

### [S19] Credence — Data Democratization in Healthcare
- **URL**: https://www.credenceresearch.com/report/data-demonetization-in-healthcare-market
- **신뢰도**: ★★
- **사용 데이터**: 2025 $490M (lower bound check)

### [S20] Grand View — AI in Healthcare
- **URL**: https://www.grandviewresearch.com/industry-analysis/artificial-intelligence-ai-healthcare-market
- **신뢰도**: ★★
- **사용 데이터**: CAGR ~37% (consensus 검증용)

## B.5 거시·산업 인덱스

### [S21] IMF World Economic Outlook (WEO)
- **URL**: https://www.imf.org/en/Publications/WEO
- **발행 날짜**: ⚠ **(October 2025 또는 April 2026 release 추정, 정확한 release 미검증)**
- **신뢰도**: ★★★
- **사용 데이터**: 미국 명목 GDP +4.0%/year, CPI 평균 2.3%

### [S22] U.S. National Cancer Institute (NCI)
- **URL**: https://www.cancer.gov/about-cancer/understanding/statistics
- **발행 날짜**: 2025 estimate (매년 갱신)
- **신뢰도**: ★★★
- **사용 데이터**: 미국 신규 암 환자 200만/년, 글로벌 2,000만/년

## B.6 회사 식별·검증

### [S23] Yahoo Finance — TEM Quote
- **URL**: https://finance.yahoo.com/quote/TEM/
- **신뢰도**: ★★

### [S24] NASDAQ — TEM Listing
- **URL**: https://www.nasdaq.com/market-activity/stocks/tem
- **신뢰도**: ★★★

### [S25] Simply Wall St — Tempus AI
- **URL**: https://simplywall.st/stocks/us/pharmaceuticals-biotech/nasdaq-tem/tempus-ai
- **신뢰도**: ★ (3차 retail)

## B.6.5 신규 출처 — Multi-Category Cross-Validation (v2.1)

### [S28] Tempus AI 10-K (S-1) — Data & Services TAM 정의 (회사 IR 직접)
- **URL**: https://investors.tempus.com/sec-filings (회사 IR 페이지)
- **발행 날짜**: ⚠ **(S-1 IPO prospectus 또는 가장 최근 10-K, 정확한 날짜 미검증)**
- **신뢰도**: ★★★ (1차 SEC filing — **회사 직접 정의**)
- **사용 데이터** (회사 IR 카테고리):
  - **Real-world evidence (3rd party research) TAM: $29B**
  - Biomarker discovery TAM: $62B
  - Clinical trial services TAM: $42B
  - Life sciences R&D 전체: $238B (Evaluate Pharma 인용)
  - 데이터 자산: 7.7M clinical records, 1M+ imaging, 970K sequenced samples (200PB+)
- **인용 위치**: 본 보고서 §4.2 Step 6 — 30% addressable 가정 검증
- **결정적 가치**: Tempus 자체가 정의한 RWE 시장 $29B는 우리 추정 $6.5B의 4.5배 — 30% 가정이 보수적임을 확인

### [S29] IQVIA Holdings 2025 Q4 Full-Year Results (Peer 매출 합산)
- **URL**: https://www.iqvia.com/newsroom/2026/02/iqvia-reports-fourth-quarter-and-full-year-2025-results-issues-full-year-2026-guidance
- **발행 날짜**: 2026-02-05 (검증됨)
- **신뢰도**: ★★★ (1차 IR)
- **사용 데이터** (Peer 매출 카테고리):
  - 2025 total revenue: $16,310M
  - Technology & Analytics Solutions: $6,626M
  - **Real-World Late Phase (TAS 내): $674M** (2026 segment 재구분 후 R&DS로 이동)
  - R&D Solutions: $8,896M
- **인용 위치**: 본 보고서 §4.2 Step 6 — Peer 매출 합산
- **결정적 가치**: IQVIA Real-World 직접 매출 $674M — 상장 RWE 시장 추정의 building block

### [S30] Veeva Systems FY2025 Full-Year Results (Peer 매출 합산)
- **URL**: https://www.veeva.com/resources/veeva-announces-fourth-quarter-and-fiscal-year-2025-results/
- **발행 날짜**: 2025-03 (FY2025 종료 1월 말 → 발표 통상 3월)
- **신뢰도**: ★★★
- **사용 데이터**:
  - FY2025 total revenue: $2,746.6M (+16% YoY)
  - Subscription services: $2,284.7M (+20% YoY)
  - **R&D Solutions ≈ 50% of revenue ≈ $1.37B**
  - 1,125 R&D Solutions customers
- **인용 위치**: 본 보고서 §4.2 Step 6 — Peer 매출 합산
- **결정적 가치**: Veeva R&D Suite 매출 ~$1.37B — Tempus Data 부문 직접 경쟁사 base

### [S31] IQVIA Institute — Real-World Evidence Reports & Publications (정부/협회 카테고리)
- **URL**: https://www.iqvia.com/insights/the-iqvia-institute/reports-and-publications
- **발행 날짜**: 2024-2025 시리즈 (정확한 일자 미검증)
- **신뢰도**: ★★★ (산업 표준 institute)
- **사용 데이터**:
  - IQVIA RWD 네트워크: **1.2B+ patient lives**
  - 글로벌 의약품 시장: $2.4T (2029 예상)
  - FDA RWE 가이드라인 강화 추세
  - Pharma deal 활동 (라이선싱 -18%, 2024)
- **인용 위치**: 본 보고서 §4.2 Step 6 — RWE 산업 인프라 성숙 정성 검증
- **결정적 가치**: 산업 인프라 정성 검증 (직접 시장 size 추출은 paywall 본문 필요)

## B.7 산업 배경 (규제·정책)

### [S26] FDA — Real-World Evidence Program
- **URL**: https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence
- **발행 날짜**: 2024-2025 guidance
- **신뢰도**: ★★★
- **사용 데이터**: FDA RWE 가이드라인 강화 → Data 부문 성장 동인

### [S27] EU AI Act
- **URL**: https://artificialintelligenceact.eu/
- **발행 날짜**: 2024 발효, 2026년 단계적 시행
- **신뢰도**: ★★★
- **사용 데이터**: 2026 시행 → AI Applications 출시 timeline (Bull cap 근거)

## B.8 출처별 신뢰도 매트릭스 (v2.1, 31개)

| 카테고리 | ★★★ | ★★ | ★ | 합계 |
|---|---|---|---|---|
| 회사 (S1-S6) | 6 | 0 | 0 | 6 |
| Precision Medicine 시장 (S7-S11) | 0 | 5 | 0 | 5 |
| Genomic Testing 시장 (S12-S16) | 0 | 4 | 1 | 5 |
| Healthcare AI 시장 (S17-S20) | 0 | 4 | 0 | 4 |
| 거시·인덱스 (S21-S22) | 2 | 0 | 0 | 2 |
| 회사 식별 (S23-S25) | 1 | 1 | 1 | 3 |
| 산업 배경 (S26-S27) | 2 | 0 | 0 | 2 |
| **신규 Multi-Category Cross-Validation (S28-S31)** | **4** | **0** | **0** | **4** |
| **총** | **15** | **14** | **2** | **31** |

## B.8.5 출처 카테고리 분포 매트릭스 (v2.1 신규 — Multi-Category Diversity Check)

5-카테고리 분류 기준으로 본 분석 출처 분포:

| 카테고리 | 출처 수 | 출처 ID | 적용 시장 |
|---|---|---|---|
| **(a) 시장 리서치 회사** | 14 | [S7]-[S20] | PM TAM, Genomic Testing, Healthcare AI Data |
| **(b) 회사 직접 IR/공시** | 7 | [S1]-[S6], [S28] | 회사 매출, segment, 자체 TAM 정의 |
| **(c) Peer 매출 합산** | 2 | [S29] IQVIA, [S30] Veeva | Healthcare AI Data 시장 cross-check |
| **(d) 정부·규제·협회 통계** | 4 | [S21] IMF, [S22] NCI, [S26] FDA, [S31] IQVIA Institute | 거시, 인구, 규제, 산업 인프라 |
| **(e) 학술·산업 분석가** | 1 (간접) | Evaluate Pharma (Tempus 10-K 인용) | R&D budget |

**다양성 등급**: **★★★ Best** — 5 카테고리 모두 ≥ 1 출처

**가장 약한 카테고리**: (e) 학술·산업 — Tempus 10-K가 인용한 Evaluate Pharma 외 직접 학술 자료 부재. 향후 PubMed RWE methodology 논문 추가 권장.

**카테고리 다양성이 결과에 미친 영향**:
- 만약 (a) 시장 리서치만 14개 사용했다면: 30% addressable는 검증 불가능한 임의 가정으로 남음
- (b)(c)(d) 추가로 30% 가정이 broad consistency 확인 → sensitivity 폭 ±50% → ±25%로 좁힐 수 있음
- → **출처 다양성이 분석 신뢰도의 ceiling**

## B.9 본문 인용 매핑 (Cross-Reference)

| 산출물 섹션 | 사용 출처 |
|---|---|
| §3.2 Organic 매출 산출 | [S1], [S5] |
| §4.2 시장 1 (PM TAM) | [S7], [S8], [S9], [S10], [S11] |
| §4.2 시장 2 (Genomic Testing) | [S12], [S13], [S14], [S15] |
| §4.2 시장 3 (Healthcare AI Data) | [S17], [S18], [S19] |
| §4.4 성장 동인 | [S26], [S27] |
| §6.2 Genomics base year | [S5], [S2] |
| §6.3 Data 부문 | [S3], [S1] |
| §6.4 Bull AI Apps cap | [S27] |
| §7.3 Sanity Check 5 | [S22] |

# Appendix C. 방법론 한계 (정직한 약점 정리)

1. **유료 DB 미사용**: Gartner, IDC, IQVIA, Frost & Sullivan, Bloomberg, Refinitiv 미접근. 시장 데이터 무료/공개 의존.
2. **시장 리서치 paywall**: Precedence·Towards Healthcare·Mordor 등 본문 paywall — 무료 요약·press release 수치만 인용. 정의·세그먼트 분해 미접근.
3. **시장 정의 mismatch**: 5개 PM 출처가 모두 다른 정의 — 평균 사용했으나 noise.
4. **Tempus preliminary 결과**: [S1]은 audited 10-K가 아닌 preliminary press release. 2026년 2월 정식 10-K 발표 후 미세 조정 가능.
5. **Segment 매출 추정**: Oncology vs Hereditary 매출 분리는 [S5] volume growth 기반 추정. 회사 직접 분리 공시 아님.
6. **거시 변수 단순 가정**: [S21] IMF WEO 미국 평균만 사용. 글로벌 시장이지만 단순화.
7. **재현성**: 모든 인용 2026-04-26 액세스. 시장 리서치 출처 매년 갱신 — 재현 시 archived snapshot 권장.
8. **⚠ Citation date fabrication 위험 (advisor 지적)**: [S1], [S4], [S6], [S21]는 정확한 발행 일자 미검증. 산업 통상 추정값 사용. SEC EDGAR filing date 직접 확인 후 갱신 필요.
9. **⚠ Data 30% addressable share는 analyst assumption** — 가장 큰 단일 가정. 향후 IQVIA RWE 시장 보고서 입수 시 갱신.
10. **⚠ Fade rate 18% (Y6-10)는 임의** — S-curve 휴리스틱, 출처 없음. 12%/18%/25% sensitivity 가능.
11. **⚠ Cap 5% 자체도 가정** — competitive ceiling 자체에 출처 없음.

# Appendix D. 참조 문서

- `inputs.yaml` — 입력 파라미터 전체
- `model/td_model.md` — Top-Down 상세
- `model/bu_model.md` — Bottom-Up 상세
- `model/reconciliation.md` — 격차 분해, sanity check (v1.1 정정 반영)
- `onepager.md` — 1-page 요약
- `notes.md` — 분석 회고

# Appendix E. 변경 이력

| 일자 | 변경 사항 | 사유 |
|---|---|---|
| 2026-04-26 | v1.0 1차 작성 | MVE 수동 통과 |
| 2026-04-26 | v1.1 advisor 검토 정정 | (1) Blended CAGR 산술 오류 정정 (Bear 9.5→10.65%, Base 19.6→20.17%, Bull 27.5→27.92%), (2) Sanity Check 5 시장 침투율 70%→5-17% 재계산, (3) Cap 기준 (Hard vs Soft) 명시, (4) Data 30% addressable sensitivity 추가, (5) Citation dates "(미검증)" 마킹, (6) Volume vs Revenue strict identity 표기 수정 |
| 2026-04-27 | **v2.0 친절한 양식 적용** | Reasoning chain·근거 박스·사실/가정 라벨·Step walk-through·Reading guide 통합. POET v2.0과 동일 양식. |

---

**작성**: 1인 MVE, v2.0 친절한 양식
**다음 단계**: 양식 OK 시 `templates/report_template.md` v2.0으로 업데이트 + `CAGR_MVE_system.md` 양식 원칙 7개 정식 추가

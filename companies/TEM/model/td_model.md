# Tempus AI — Top-Down 매출 Path

Base Year: 2025 (organic) | Currency: USD nominal | Horizon: 2026-2035 (10Y)

---

## Approach (a) — 통합 TAM × 점유율

### 시장 path (Precision Medicine global)
- 2025 base: $114.3B (4-source mean)
- CAGR: 15.5% (균일 가정)
- 2035 size: 114.3 × (1.155)^10 = **$483.2B**

### 점유율 path (linear, 2025 → 2035)

| 시나리오 | 2025 | 2035 |
|---|---|---|
| Bear | 0.79% | 0.70% |
| Base | 0.79% | 1.50% |
| Bull | 0.79% | 2.50% |

### Revenue 2035 (USD MM)

| 시나리오 | Market × Share | 2035 Revenue |
|---|---|---|
| Bear | 483,200 × 0.70% | $3,382 |
| Base | 483,200 × 1.50% | $7,248 |
| Bull | 483,200 × 2.50% | $12,080 |

### CAGR (vs 2025 organic $901M)

| 시나리오 | 2035 / 2025 | CAGR (10Y) |
|---|---|---|
| Bear | 3.75x | **14.1%** |
| Base | 8.04x | **23.2%** |
| Bull | 13.41x | **29.6%** |

**Approach (a) caveat**: 통합 TAM이 너무 광의(제약·약물·장비 포함). 점유율 ceiling 5%까지 헤드룸 크지만, addressable share는 더 좁음.

---

## Approach (b) — 부문별 시장 × 부문별 점유율

### Genomics 부문

**시장 (Precision Genomic Testing)**:
- 2025 base: $17.9B (Precedence)
- CAGR: 12.5% (균일)
- 2035 size: 17.9 × (1.125)^10 = **$58.1B**

**점유율 path**:

| 시나리오 | 2025 | 2035 |
|---|---|---|
| Bear | 3.27% | 3.00% |
| Base | 3.27% | 6.00% |
| Bull | 3.27% | 9.00% |

**Genomics Revenue 2035 (USD MM)**:

| 시나리오 | 계산 | 2035 |
|---|---|---|
| Bear | 58,100 × 3.0% | $1,743 |
| Base | 58,100 × 6.0% | $3,486 |
| Bull | 58,100 × 9.0% | $5,229 |

### Data & Applications 부문

**시장 (Healthcare AI addressable subset)**:
- 2025 base: $6.5B = AI in healthcare $21.7B × **30% addressable share** (⚠ analyst assumption, no external citation)
- CAGR: explicit 30% (Y1-5) → fade 18% (Y6-10) → effective ~23.7%
- 2030: 6.5 × 1.30^5 = $24.1B
- 2035: 24.1 × 1.18^5 = **$55.2B**

⚠ **Sensitivity (advisor 검토 반영)** — 30% addressable는 analyst assumption. 영향 큼:

| Share | 2025 시장 | Tempus 현재 점유율 | Bull TD Data 2035 |
|---|---|---|---|
| 15% | $3.25B | 9.7% (ceiling 20%의 절반) | $3,588M |
| **30% (채택)** | $6.5B | 4.86% | **$7,176M** |
| 45% | $9.77B | 3.23% | $10,783M |

상세: `model/reconciliation.md` §5

**점유율 path**:

| 시나리오 | 2025 | 2035 |
|---|---|---|
| Bear | 4.86% | 4.00% |
| Base | 4.86% | 8.00% |
| Bull | 4.86% | 13.00% |

**Data Revenue 2035 (USD MM)**:

| 시나리오 | 계산 | 2035 |
|---|---|---|
| Bear | 55,200 × 4.0% | $2,208 |
| Base | 55,200 × 8.0% | $4,416 |
| Bull | 55,200 × 13.0% | $7,176 |

### 부문 합산 (Approach b)

| 시나리오 | Genomics | Data | Total 2035 | 2035/2025 | CAGR |
|---|---|---|---|---|---|
| Bear | 1,743 | 2,208 | $3,951 | 4.39x | **15.9%** |
| Base | 3,486 | 4,416 | $7,902 | 8.77x | **24.2%** |
| Bull | 5,229 | 7,176 | $12,405 | 13.77x | **29.9%** |

---

## TD 통합 결과 (Approach a vs b 비교)

| 시나리오 | Approach (a) CAGR | Approach (b) CAGR | 격차 (p.p.) |
|---|---|---|---|
| Bear | 14.1% | 15.9% | +1.8 |
| Base | 23.2% | 24.2% | +1.0 |
| Bull | 29.6% | 29.9% | +0.3 |

**채택**: Approach (b)가 부문 driver 정합성 높음. Reconciliation에서는 Approach (b)를 TD로 채택.

**TD CAGR 채택값**:
- Bear: **15.9%**
- Base: **24.2%**
- Bull: **29.9%**

---

## 점유율 ceiling check

| 부문 | 2035 Base 점유율 | Ceiling | OK? |
|---|---|---|---|
| Precision Medicine 통합 (a) | 1.50% | 5.00% | ✓ |
| Genomic Testing (b) | 6.00% | 20.00% | ✓ |
| Healthcare AI Data subset (b) | 8.00% | 20.00% | ✓ |

Bull 시나리오도 모든 ceiling 미달 (Genomics 9% < 20%, Data 13% < 20%) — **점유율 ceiling은 binding constraint 아님**. 따라서 미래 매출은 시장 성장률과 점유율 가정에 더 민감.

---

## 가정의 근거 (왜 이 share path를 골랐나)

**Bear 가정**:
- Foundation Medicine, Guardant, Natera 등 종양학 검사 강자가 시장 점유율 잠식
- 데이터 부문은 Veeva, IQVIA, Komodo Health 등이 RWE 강자라 신규 계약 둔화
- 2025년 Ambry 통합 시너지 미달

**Base 가정**:
- Tempus가 oncology + hereditary cross-sell로 종양학 검사 시장에서 계속 점유 확대
- AI 응용(Tempus One, Lens)이 클리닉 매출 견인
- 데이터 자산(unique patients, multi-modal)이 경쟁 우위로 작동

**Bull 가정**:
- AI 응용이 폭발적 성장 (낮은 base에서 +50% 5년)
- Genomics ASP 인상 가능 (FDA 가이드라인 변화)
- Pharma 파트너십 다수 체결로 데이터 라이선싱 확대

---

## 단순화 (실제 정밀도 vs MVE 한계)

- 시장 CAGR을 균일 적용 (Genomics 12.5%, Data fade 30→18%) — 풀버전이라면 explicit/fade phase 분리
- 점유율 path는 linear interpolation — 풀버전이라면 S-curve adoption
- ASP 변화는 Bottom-Up에서만 반영 — TD는 단순 시장×점유율
- 환율 영향 없음 (USD functional currency)

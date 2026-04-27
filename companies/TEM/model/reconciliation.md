# Tempus AI — Reconciliation & Sanity Check

**버전**: v1.1 (2026-04-26 산술 오류 수정 + cap 기준 명시 + sanity 5 재계산)

---

## 1. 격차 정량화

| 시나리오 | TD 2035 | BU 2035 | 격차 ($M) | 격차 % | 임계값 (±10%) |
|---|---|---|---|---|---|
| Bear | 3,951 | 2,021 | -1,930 | -48.8% | ❌ 초과 |
| Base | 7,902 | 4,728 | -3,174 | -40.2% | ❌ 초과 |
| Bull (cap) | 12,405 | 9,538 | -2,867 | -23.1% | ❌ 초과 |

CAGR 격차: Bear 7.5p.p., Base 6.2p.p., Bull 3.3p.p.

**모든 시나리오 임계값 초과**. Hybrid 기업의 시장 정의 자체가 두 사업의 시장과 정확히 일치하지 않아 본질적으로 격차가 큼. 격차 임계값 ±10%는 hybrid 기업에 너무 엄격 — 향후 ±25%로 조정 필요.

---

## 2. 격차의 변수별 분해 (Base case 기준)

Base 격차 $3,174M의 원인:

| 부문 | TD 2035 | BU 2035 | 부문 차이 | 차이 비중 |
|---|---|---|---|---|
| Genomics | 3,486 | 2,278 | -1,208 | 38% |
| Data | 4,416 | 2,450 | -1,966 | 62% |

**Genomics 격차 원인**:
- TD: 시장 $58.1B × 점유율 6.0% = $3,486M (점유율 상승 가정 3.27%→6.0%)
- BU: Oncology 18% volume + 2% price + Hereditary 15% volume = $2,278M
- TD가 capacity 제약 무시한 점유율 상승 가정

**Data 격차 원인**:
- TD: 시장 $55.2B × 점유율 8.0% = $4,416M
- BU: NRR 110% + 신규계약 20%로 매출 18%/y → $2,450M
- TD의 점유율 상승(4.86%→8%)이 BU driver-기반 성장보다 빠름
- **추가 caveat**: TD Data 시장 자체가 "AI in healthcare × 30% addressable" 가정에 민감 (§5 sensitivity 참조)

### 종합 진단
- TD는 "시장이 크게 성장하니 회사 점유율이 자동으로 따라간다"는 가정
- BU는 "lab capacity, sales force, regulatory, NRR 등 driver별 한계 반영"
- **BU가 자원 제약·실현 가능성 측면에서 더 robust** → 가중치 BU 우위

---

## 3. Cap 적용 기준 (자원 제약 처리 일관성)

advisor 지적에 따라 selective application 비판 해소를 위해 cap 적용 기준을 명시:

### Hard Cap (반드시 cap 적용)
**조건**: 외생적 제약, 자본·인력 투입으로 단축 불가, 절대 시간 lead time
- **예**: 규제 승인 timeline (EU AI Act 2026 시행, FDA SaMD 가이드라인), 임상시험 단계 진행, 특허 만료 일정
- **TEM 적용**: AI Applications Bull $6,706M → $3,000M (50% 하향)
  - EU AI Act 2026 단계적 시행 → 5년 내 출시 가능 production 수 제약
  - FDA SaMD 변화로 새 응용 출시 timeline 지연 가능
  - 이는 capex로 해결 안 되는 외생 제약

### Soft Cap (cap 안 함, ramp risk만 명시)
**조건**: 내생적 제약, 자본·인력 투입으로 해결 가능, 12-24개월 lead time
- **예**: 검사실 capacity 확장, 영업 인력 ramp, 데이터 엔지니어링 인력
- **TEM 적용**: Genomics Bull cap 안 함, ramp risk 명시
  - Oncology Bull volume +25% Y1-5: lab capacity ~3x 필요 (lead time 1-2y) — 조달 가능
  - Sales force 350 → 600+: ramp 12-18mo — 조달 가능
  - Data engineering Base 600-800명: 인력 시장 경쟁 치열 — 가능하나 borderline
  - 이는 자본 충분(IPO 자금 $400M+)하므로 시간 비용만 발생, cap 적용 안 함

### 두 cap의 일관성
- **Hard cap**: AI Apps Bull (외생적 규제) → 산식에 $3.0B로 cap 반영
- **Soft cap**: Genomics Bull (내생적 capacity) → 산식 그대로, 보고서에 ramp risk·실현 시점 위험 명시

이 기준으로 두 cap을 다르게 적용한 것은 **임의가 아니라 제약의 본질 차이**에 기반.

---

## 4. Sanity Check 8개 (재계산 포함)

| # | 항목 | 결과 | 메모 |
|---|---|---|---|
| 1 | 점유율 ceiling | ✓ Pass | 모든 시나리오·시장에서 ceiling 미달 |
| 2 | Segment 합 일치 | ✓ Pass | BU base 합 $901M 정확 |
| 3 | 통화 일관성 | ✓ Pass | USD nominal 통일 |
| 4 | FX·인플레 일관성 | ✓ Pass | USD functional, FX 노출 없음 |
| **5** | **시장 침투율 한계 (재계산)** | **✓ Pass** | **하단 상세 — 70%는 오류, 실제 5-15%** |
| 6 | 자원 제약 | ⚠ Hard cap 적용 | Bull AI Apps $6.7B → $3.0B (regulatory) |
| 7 | Base year cycle | ✓ Pass | 2025는 IPO 직후 정상 |
| 8 | 마진-성장 trade-off | n/a | 본 모델은 매출만 — 별도 분석 필요 |

### Check 5 재계산 (이전 보고 오류 정정)

**이전 잘못된 보고**: "Bull 시 글로벌 종양 환자 70%+ 검사 — 비현실적"

**재계산** (ASP 가정 명시):

| 가정 | Bull Oncology 2035 매출 | Implied tests | Tests / 글로벌 신규 암 환자 (20M/y) |
|---|---|---|---|
| ASP $1,000 (저단가, 단순 분자검사) | $3,499M | 3.5M tests | 17.5% (1 test/환자), 8.7% (2 tests/환자) |
| **ASP $3,500 (종양 NGS panel 평균, 채택)** | $3,499M | **1.0M tests** | **5.0%** (1 test/환자), **2.5%** (2 tests/환자) |
| ASP $5,000 (high-end CGP) | $3,499M | 0.7M tests | 3.5% |

**채택 ASP $3,500**: Foundation Medicine FoundationOne CDx, Guardant360, Tempus xT/xR 등 종양 NGS panel 평균 $3,000-5,000. Tempus 평균 ASP는 회사 IR에 직접 공시되지 않으나 산업 평균 사용.

**침투율 결론**: 5-17% 범위 — 글로벌 신규 암 환자의 binding 한계 ($22, NCI 데이터)에 도달 안 함. ✓ **Pass** (이전 70% 보고는 산술 오류).

---

## 5. Data 시장 Addressable Share Sensitivity

**이슈**: `inputs.yaml > top_down.approach_b.data_market.addressable_share_of_total_ai_health: 0.30`은 출처 없는 **analyst assumption**. AI in healthcare 광의 시장에서 Tempus addressable subset 비중을 임의로 30% 설정. 결과 영향이 큼.

### Sensitivity 시나리오

| Addressable Share | Data 시장 2025 | Data 시장 2035 (effective CAGR 23.7%) | Tempus 현재 점유율 | Bull 13% × 2035 시장 |
|---|---|---|---|---|
| 15% (보수) | $3.25B | $27.6B | **9.7%** (이미 ceiling 20%의 절반) | $3,588M |
| **30% (Base 채택)** | **$6.5B** | **$55.2B** | **4.86%** | **$7,176M** |
| 45% (공격) | $9.77B | $82.95B | 3.23% | $10,783M |

### Data TD Bull 시나리오 영향

| Share 가정 | Genomics TD Bull | Data TD Bull | Total TD Bull | TD Bull CAGR |
|---|---|---|---|---|
| 15% | $5,229M | $3,588M | $8,817M | 25.6% |
| **30% (채택)** | $5,229M | $7,176M | **$12,405M** | **29.9%** |
| 45% | $5,229M | $10,783M | $16,012M | 33.3% |

**해석**: addressable share 가정에 따라 Bull TD CAGR이 ±4p.p. 변동. 30%는 본 분석 채택값이지만 정확한 출처 없음 — 향후 IQVIA RWE 시장 보고서 또는 Veeva·Komodo Health 등 직접 경쟁사의 addressable market 정의 입수 시 갱신 필요.

**현재 표기**: `inputs.yaml`에 명시적 "analyst assumption" 라벨 추가됨.

---

## 6. 통합 CAGR 가중 산출 (산술 재계산)

### 가중치 결정 근거
- Bear/Base는 격차 큼(-40~-49%) → BU 신뢰도 더 높게 (BU 가중 ↑)
- Bull은 격차 작음(-23%) → 균형

### 정확한 가중평균 계산

| 시나리오 | TD CAGR | BU CAGR | TD weight | BU weight | **Blended CAGR** |
|---|---|---|---|---|---|
| Bear | 15.9% | 8.4% | 0.30 | 0.70 | **0.30×15.9 + 0.70×8.4 = 10.65%** |
| Base | 24.2% | 18.0% | 0.35 | 0.65 | **0.35×24.2 + 0.65×18.0 = 20.17%** |
| Bull | 29.9% | 26.6% | 0.40 | 0.60 | **0.40×29.9 + 0.60×26.6 = 27.92%** |

### 매출 path 재계산 (Blended CAGR 적용)

| Year | Bear ($M) | Base ($M) | Bull ($M) |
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

(주: 정확한 값. 이전 v1.0 보고의 Bear $2,236M / Base $5,396M / Bull $10,232M는 산술 오류였음)

---

## 7. 변경 이력

| 버전 | 일자 | 변경 |
|---|---|---|
| v1.0 | 2026-04-26 | 1차 작성 |
| **v1.1** | **2026-04-26** | **advisor 검토 반영: (1) Blended CAGR 산술 오류 수정 (Bear/Base/Bull 모두), (2) Sanity Check 5 시장 침투율 재계산 (70% → 5-17%), (3) Cap 적용 기준 (hard vs soft) 명시, (4) Data addressable share 15/30/45% sensitivity 추가, (5) 매출 path 표 정확한 수치로 재계산** |

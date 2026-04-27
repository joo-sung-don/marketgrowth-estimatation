# POET Technologies (NASDAQ: POET) — 10Y CAGR 추정

**Base Year**: 2025 actual ($1.07M, organic) | **Currency**: USD nominal | **Horizon**: 2026-2035 | **M&A**: Excluded

---

## 결론 (Executive Summary)

| 시나리오 | 2035 Revenue | **CAGR (2025→2035)** | **CAGR (2026E→2035)** |
|---|---|---|---|
| Bear | $200M | **68.7%** | **33.3%** |
| **Base** | **$688M** | **90.7%** | **38.7%** |
| Bull (cap) | $1,514M | **106.6%** | **43.1%** |

**핵심 메시지**:
- 2025 base $1.07M micro-revenue → 10Y CAGR 절대값 비정상. **2026E base 9Y CAGR (33-43%)이 더 의미 있음**
- TD-BU endpoint 격차 ≤4% (단일 segment + 동일 cap → 자연스럽게 일치, TEM hybrid와 다름)
- Bull은 silicon photonics 5% market share **Hard cap binding** (raw $1,800M → cap $1,514M)
- Soft cap (foundry, headcount, qualification)은 ramp risk만 명시 — 자본 runway 8-10년 cover
- Subset sensitivity: silicon photonics 100% addressable 가정. 25%/35% 보수 가정 시 Bull TD 75-65% 축소
- Bear/Bull 격차 7.6배 — pre-commercial → commercial 전환의 binary 위험

---

## 시장 분석 요약

| 시장 | 2025 Size | CAGR (2025-2035) | 2035 Size | POET 2025 점유율 |
|---|---|---|---|---|
| Silicon Photonics (채택) | $3.0B (5-source mean) | 26% | $30.3B | 0.036% |
| AI Optical Transceiver (cross) | $3.7B | 19.8% | $13.1B (2032) | n/a |

성장 동인: AI 데이터센터 capex, 800G→1.6T→3.2T 속도 transition, POET Optical Interposer 차별화 / 위협: Marvell·Broadcom in-house silicon photonics

---

## 회사 분석 요약

**Segment 매출 (2025 actual)**: 단일 segment (Optical Engines) $1.07M
**2024 매출**: $41,427 (pre-revenue) → 2025 +2,494% YoY ramp
**2025 net loss**: -$62.96M (cash burn)
**2026 plan**: 30,000 optical engines 출하 (회사 발표)
**자본**: $625M+ 누적 (Q4 2025 $225M + 2026년 1월 $150M + 기존), runway 8-10년

**파트너십**: Semtech (1.6T receiver), Sivers (light source), NTT (mobile AI telecom)

---

## 추정 결과

### 매출 path (Blended, $MM)

| Year | Bear | Base | Bull (cap) |
|---|---|---|---|
| 2025 | 1.07 | 1.07 | 1.07 |
| 2026 | 15 | 36 | 60 |
| 2030 | 88 | 350 | 477 |
| 2035 | **200** | **688** | **1,514** |

### Sanity Check 결과

| 항목 | 결과 | 메모 |
|---|---|---|
| 점유율 ceiling | ⚠ Hard cap | Bull 5.94% → 5.00% (silicon photonics fragmented oligopoly) |
| Segment 합 | ✓ Pass | 단일 segment |
| 통화 일관성 | ✓ Pass | USD nominal |
| FX·인플레 | ✓ Pass | USD functional |
| 시장 침투율 (units) | ⚠ Borderline | Bull 1M units / 글로벌 10M = 10% |
| 자원 제약 | ⚠ Soft cap | foundry/headcount ramp risk 명시 |
| Base year cycle | ⚠ Special | 2025 pre-commercial → 2026 base 추가 보고 |
| Organic vs M&A | ⚠ Note | 회사 M&A 표명 — organic만 추정 |

---

## 핵심 가정 5가지

1. Silicon Photonics 시장 CAGR 26% (5-source 평균)
2. 2026 Base 30K units × $1,200 ASP = $36M (회사 plan 직접 반영)
3. Bull 5% market share Hard cap (silicon photonics fragmented oligopoly)
4. Soft cap (foundry, headcount)은 cap 안 함 — 자본 runway 8-10년
5. M&A 효과 불포함 (organic only) — 회사 $625M 자본 활용 표명, 발생 시 위로

## 핵심 리스크 3가지

1. Production qualification 지연 (2H 2026 shift, China 이동 영향)
2. 고객 집중 (현재 2개 customer 의존, 1개 이탈 시 -50%)
3. 경쟁 강자 (Marvell·Broadcom in-house silicon photonics 가속 시 design win 잠식)

---

## 데이터 출처

- 회사: POET Q3 2025 Financial Results [S1], $5M Production Order [S2]
- Silicon Photonics: Mordor [S6], MarketsandMarkets [S7], Fortune [S8], Market Research Future [S10] (CAGR 26% 채택)
- AI Optical: DataM [S11], 360iresearch [S12]
- 글로벌 트랜시버 출하: LightCounting [S13]
- 거시: IMF WEO [S17]

상세 출처 명세 (17개 출처, 본문 인용 매핑, 출처 한계 8개): `report.md` Appendix B

---

## 참조 문서
- `inputs.yaml` — 입력 파라미터
- `model/td_model.md` — Top-Down 상세
- `model/bu_model.md` — Bottom-Up 상세
- `model/reconciliation.md` — 격차 분해·sanity·통합
- `report.md` — 종합 보고서 (citations 포함)
- `notes.md` — 분석 회고

**작성일**: 2026-04-26 | **분석 단계**: MVE 1차 통과 (TEM v1.1 lessons 반영)
**Next**: 2026 Q1 실적 발표 후 production ramp 검증, driver path 재보정

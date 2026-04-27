# 기업 매출 CAGR 추정 리서치 프로세스 (Top-Down × Bottom-Up Triangulation)

## Context

분석 대상 기업의 향후 10년간 연평균 매출 성장률(CAGR)을 추정하기 위한 리서치 프레임워크. 두 가지 독립적 추정 경로(Top-Down: 시장규모 × 점유율 / Bottom-Up: 단위경제 적층)를 각각 구축하고, 두 결과를 조정(reconciliation)하는 방식으로 추정의 신뢰도를 확보한다. 산업은 분석 시점마다 달라지므로 본 프레임워크는 산업 불문 universal 프로세스를 본문으로 두고, 산업별 driver 세트는 부록으로 정리한다.

### 확정된 분석 파라미터
| 항목 | 설정값 | 함의 |
|---|---|---|
| 예측 기간 | **10년 (장기)** | S-curve·기술 도입 곡선·terminal growth 가정이 결과를 지배. Explicit phase(1–5년)와 Fade phase(6–10년) 구분 필수 |
| 기준 통화 | **USD** | 비-USD 매출은 환율 가정으로 환산. spot vs forward vs PPP 중 하나 명시 |
| 가격 기준 | **명목 (Nominal)** | 인플레이션 가정 명시 필요 (글로벌 평균 / 국가별 CPI 적용 여부) |
| M&A 처리 | **유기적(Organic) 성장만** | 과거 M&A로 편입된 매출은 inorganic 분리. 미래 M&A 가정 불포함. 점유율 추정과 일관성 확보 |

---

## Phase 0 — 사전 준비 (Scoping & Data Inventory)

### Task 0.1 분석 대상 기업의 정의 확정
- 법적 entity 범위 (모회사/연결/지분법)
- 사업 부문(segment) 분류 — 회사 공시 기준 vs 자체 재분류
- 지역(geography) 분류 — 보고 기준 vs 분석 기준
- Base year 매출 확정 (Organic 기준 재계산 — 과거 M&A 편입분 제외)
- **Sanity check**: base year가 호황/불황 cycle peak/trough인지 확인. cycle 영향 큰 산업이면 3년 평균 매출을 base로 사용

### Task 0.2 시장(Market) 정의 확정
- 산업 분류 코드 매핑 (NAICS / SIC / GICS / KSIC)
- 시장 경계 정의: 제품 시장(product market) vs 사용 사례 시장(use-case market)
- TAM / SAM / SOM 3-tier 정의
  - **TAM**: 이론적 최대 (지리/제품 제약 없음)
  - **SAM**: 회사가 도달 가능한 지리·제품 범위
  - **SOM**: 현실적 점유 가능 (경쟁·인지도·유통망 제약 반영)

### Task 0.3 데이터 소스 인벤토리 작성
| 카테고리 | 1차 소스 | 2차 소스 | 신뢰도 |
|---|---|---|---|
| 회사 매출 실적 | 10-K / 사업보고서 / 분기 IR | Bloomberg, S&P CapIQ | ★★★ |
| 시장 규모 (IT·SaaS) | Gartner, IDC, Forrester | Statista, Grand View | ★★ |
| 시장 규모 (소비재) | Euromonitor, Nielsen, Mintel | Statista | ★★ |
| 시장 규모 (헬스케어) | IQVIA, Evaluate Pharma | EvaluatePharma | ★★ |
| 시장 규모 (산업재) | 산업협회, 정부 통계 | 무역협회, KOSIS | ★★ |
| 거시 변수 | IMF WEO, World Bank, OECD | 한국은행, FRED | ★★★ |
| 환율 가정 | IMF WEO, Bloomberg consensus | 은행 forecast | ★★ |
| 애널리스트 컨센서스 | Refinitiv I/B/E/S, FactSet | Bloomberg BEst | ★★ |
- **원칙**: 시장규모는 최소 **3개 독립 소스 교차 검증**, 회사 데이터는 1차 공시 우선
- **메타데이터 기록**: 출처명, 발행일, 정의 범위, 통화/연도 기준 — 파일에 row마다 명시

### Task 0.4 가정 변수 패널(Assumption Pane) 설계
하나의 시트에 다음을 모아 단일 진실원(single source of truth)로 운영:
- 거시: 글로벌 GDP, 핵심 국가 GDP, USD 환율 path, 인플레이션 path
- 산업: 산업 CAGR (low/base/high), 침투율 ceiling
- 회사: 점유율 path, segment mix 변화, 가격 인상률, 신제품 기여도

---

## Phase 1 — Top-Down 추정 (Market × Share)

### Task 1.1 시장 규모 (Base Year)
1. 위 인벤토리에서 시장 규모 데이터 3개 이상 수집
2. 정의 차이 정규화 (어떤 소스는 hardware 포함, 다른 소스는 software only — 회사 사업과 매칭)
3. 통화·연도 기준 통일 (USD, base year)
4. **Cross-check**: 상장 peer 매출 합계 vs 시장 규모 — 비상장 비중이 비현실적이면 (예: 80% 이상) 시장 정의 재검토

### Task 1.2 시장 성장 동인 분석 (10년 horizon)
- **PESTEL 6 force 분석**: 정치·경제·사회·기술·환경·법률 각 항목별 향후 10년 변화 가설
- **기술 도입 곡선 (S-curve / Bass Diffusion)**: 시장이 도입기 / 성장기 / 성숙기 / 쇠퇴기 중 어디?
  - 도입기·성장기: 침투율(p) 모델링이 핵심
  - 성숙기: 교체 수요(replacement) + 가격 mix 변화
  - 쇠퇴기: substitute 위협, 시장 재정의
- **거시 연동**: 시장 성장률을 GDP·인구·소득·산업 생산 등 거시 변수의 함수로 분해 (탄력성 추정)

### Task 1.3 시장 규모 미래 path (Year +1 ~ +10)
세 가지 경로를 모두 산출 후 비교:
1. **외부 컨센서스**: Gartner/IDC 등 시장 CAGR 가져와 단순 외삽
2. **자체 driver 모델**: `Market(t) = Population(t) × Penetration(t) × ASP(t)` 같은 근본 식
3. **삼각측량**: 1·2를 비교하고 격차의 원인 진단
- **Phase 분리**: Year 1–5는 explicit (변수별 path 명시), Year 6–10은 fade-to-terminal (성숙기 GDP+α로 수렴)
- **Sanity check**: 시장 규모가 인구/사업장 수 한계, 가처분 소득 한계를 초과하지 않는지

### Task 1.4 점유율(Market Share) 미래 path
1. 현재 점유율 = Base year 회사 매출 / Base year 시장 규모 (정의 일치 확인)
2. 점유율 변화 가설 수립 — Porter's 5 Forces 기반:
   - 신규 진입 위협 / 대체재 위협 / 공급자·구매자 교섭력 / 경쟁 강도
3. 경쟁 구도 시나리오:
   - 정체 (Status quo): 현재 점유율 유지
   - 점진적 확대/축소 (Drift): historical 추세 연장
   - Disruption: 기술·규제 변화로 점유율 재편
4. **점유율 천장(ceiling) 명시**:
   - 통상 50%+는 반독점·고객 집중 우려로 비현실적
   - 산업 구조에 따라 (자연독점은 70%+ 가능, fragmented는 20%도 한계)
5. Year 1–10 점유율 path 산출

### Task 1.5 Top-Down 매출 산출
- `Revenue_TD(t) = Market(t) × Share(t)`
- 환율·인플레이션 변환: 시장 규모와 회사 매출의 통화·실명목 기준이 **반드시 일치**해야 함
- Bull / Base / Bear 3 시나리오로 산출

---

## Phase 2 — Bottom-Up 추정 (Volume × Price, Segment Build-up)

### Task 2.1 매출 분해 (Revenue Decomposition)
회사 사업 구조에 따라 다음 중 적합한 축으로 분해:
- **Segment**: 사업부문별 (회사 공시 기준 또는 자체 재분류)
- **Geography**: 지역별 (북미/유럽/아시아/기타)
- **Product / SKU**: 핵심 제품군별
- **Customer**: 고객 유형별 (Enterprise / SMB / Consumer)
- 분해 깊이는 segment 매출의 80% 이상이 직접 추정 가능한 수준까지

### Task 2.2 산업별 driver 세트 적용
**산업별로 driver가 완전히 달라지므로 부록 A의 산업별 template 참조하여 적용.**
공통 골격은 `Revenue = Volume × Price`이며, Volume과 Price를 다시 분해.

### Task 2.3 각 driver의 미래 path (10년)
드라이버별로 다음 4가지 근거를 모두 검토 후 path 결정:
1. **Historical**: 과거 3–5년 실제 추세
2. **Management guidance**: 경영진 mid-term plan, capex plan
3. **Industry benchmark**: 동종 peer 평균/중위
4. **Causal model**: 거시·산업 driver와의 인과 관계

각 driver path는 **explicit (1–5년) + fade (6–10년) → terminal**로 구성:
- Terminal 가정의 합리성: 영구 성장률은 long-run nominal GDP 이하 (산업 성숙도 따라 차감)

### Task 2.4 자원 제약(Resource Constraint) 점검
Bottom-up에서 가장 자주 빠지는 sanity check:
- **CAPEX 제약**: 매출 성장에 필요한 capex가 회사의 capex capacity 내인가?
- **인력 제약**: 인력 증가율이 산업 평균·노동시장 가용성 내인가?
- **생산능력 제약**: capacity expansion 리드타임 (제조: 2–3년, 정유·화학: 5년+)
- **유통망 제약**: 채널 capacity (점포·딜러·플랫폼 슬롯)
- 제약 위배 시 driver path 하향 조정

### Task 2.5 Bottom-Up 매출 산출
- 모든 segment·driver를 적층하여 연도별 매출
- Segment 합계 매출 ↔ 회사 보고 매출 reconciliation
- Bull / Base / Bear 3 시나리오로 산출

---

## Phase 3 — Reconciliation (더블체크의 핵심)

### Task 3.1 격차 정량화
- `Gap(t) = (Revenue_BU(t) - Revenue_TD(t)) / Revenue_TD(t)`
- 격차가 ±10% 이내: 상호 검증 성공, 가중평균
- 격차가 ±10–25%: 핵심 변수 재검토 필요
- 격차가 ±25% 초과: 근본 가정 충돌 — 재설계

### Task 3.2 격차의 변수별 분해 (Variance Decomposition)
TD와 BU의 차이를 변수 단위로 분해:
1. **시장 정의 차이**: TD의 market과 BU의 segment 합이 같은 universe인가?
2. **점유율 vs 단위경제 충돌**: BU에서 추정한 volume이 TD market 대비 implied share를 계산해 비교
3. **가격 가정 충돌**: TD의 ASP path와 BU의 price driver path
4. **환율·인플레 가정**: 두 모델의 거시 가정 동일성 확인
5. **시점 mismatch**: 회계연도 vs 캘린더년도

### Task 3.3 합리성 체크리스트 (양 모델 공통)
필수 체크 항목:
- [ ] **점유율 천장**: implied share가 50%+ (또는 산업별 한계) 초과하지 않음
- [ ] **시장 침투율 한계**: TAM 대비 실제 도달 가능한 인구·사업장 수 초과하지 않음
- [ ] **자원 제약**: CAPEX·인력·capacity 가용 범위 내
- [ ] **마진-성장 trade-off**: 성장 가속 시 마진 압박 vs 회사 영업 레버리지
- [ ] **명목 vs 실질 일관성**: 시장규모(명목 USD)와 회사매출(명목 USD) 일치
- [ ] **사이클 효과**: base year가 호황/불황이면 cycle-adjusted 수치 사용
- [ ] **환율 일관성**: TD market과 BU revenue 환율 가정 동일
- [ ] **인플레이션 일관성**: 가격 인상률 가정에 인플레이션 path 반영

### Task 3.4 외부 벤치마크 비교
- **애널리스트 컨센서스**: 자체 추정과의 격차가 5%p 이상이면 가정을 의심
- **경영진 가이던스**: 회사 발표 mid-term target과 비교
- **동종 peer CAGR**: 유사 사이즈·유사 단계 peer의 historical·forecast CAGR
- **이전 추정의 적중률**: (가능하면) 동종 시장의 과거 forecast vs 실제 적중률

### Task 3.5 통합 CAGR 산출
- TD CAGR과 BU CAGR을 신뢰도 가중 평균
- 가중치 산정 근거:
  - 데이터 품질 (1차 vs 2차 소스 비중)
  - 모델 변수의 검증 가능성
  - 격차 분해 결과 (어느 모델이 더 robust한 가정인가)
- **최종 산출식**: `CAGR = (Revenue_Y10 / Revenue_Y0)^(1/10) − 1`
- Bull / Base / Bear + 확률 가중 기대값 함께 보고

### Task 3.6 민감도 분석 (Sensitivity / Tornado)
- 핵심 변수 ±10% 변화 시 CAGR 영향
- 상위 5–7개 변수만 tornado chart로 시각화
- "CAGR이 가장 민감한 가정 1–2개"가 monitoring KPI

---

## Phase 4 — 산출물 및 추적

### Task 4.1 산출 문서 구조
1. **Executive Summary** (1p): TD CAGR, BU CAGR, 통합 CAGR, 핵심 가정 5가지, 핵심 리스크 3가지
2. **시장 분석** (3–5p): 시장 정의, 규모, 성장 동인, 시장 규모 path
3. **회사 분석** (3–5p): segment, driver path, 점유율 path
4. **추정 결과** (2–3p): TD/BU 결과, reconciliation, 시나리오, sensitivity
5. **가정 패널** (1p): 모든 가정과 출처 링크
6. **Appendix**: raw data, 출처별 정의 차이, 산업별 driver template

### Task 4.2 추적·업데이트 프로세스
- **분기별 actual vs forecast 비교**: 실적 발표 시 driver별 적중률
- **가정 변경 로그**: 가정이 바뀌면 변경일·사유·영향 기록
- **트리거 정의**: 무엇이 일어나면 추정을 재구축하는가 (e.g. 점유율 ±5%p 변화, 시장 CAGR ±2%p 변화, 신규 규제)

---

## 데이터 품질 원칙 (전 단계 공통)
- 1차 소스 우선 (감사보고서 > 산업 리포트 > 미디어)
- 시장 규모는 최소 3개 독립 소스 교차 검증
- 모든 데이터는 출처·발행일·통화·연도·정의 범위를 메타데이터로 기록
- 추정값과 실측값을 시각적으로 구분 (셀 색상 / 표기법)
- 가정 변수는 단일 패널에서 관리 — 모든 계산식은 이 패널을 참조

---

## Appendix A — 산업별 Bottom-Up Driver Template

| 산업 | Volume Driver | Price Driver | 핵심 KPI | 자원 제약 |
|---|---|---|---|---|
| **SaaS** | 신규 고객 수, NRR, GRR, Churn | ARPU, 가격 인상률, mix shift | CAC payback, LTV/CAC, Magic Number | Sales capacity, R&D headcount |
| **제조** | 출하량, Capacity, Utilization | ASP, raw material pass-through | OEE, Yield, Backlog | CAPEX cycle (2–5년 lead time) |
| **리테일** | 점포 수, 객수, 평방미터당 매출 | 객단가, basket size, mix | SSSG, 신규 점포 ramp-up curve | 부동산·인력, 공급망 |
| **마켓플레이스** | Active users, transactions/user | Take rate, AOV | GMV, frequency, retention | Network effect, 결제·물류 인프라 |
| **헬스케어 (제약)** | 처방 환자 수, 적응증 확대 | List price, rebate, 보험 mix | 시장 침투율, peak sales | 임상·승인 timeline, 제조 capacity |
| **금융 (은행/보험)** | AUM, 대출 잔액, 보험 신계약 | Spread, 수수료율, 손해율 | NIM, RoA, cost-to-income | 자기자본 규제, 신용 cycle |
| **에너지 / 자원** | 생산량(boe/d), reserves | Commodity price, premium/discount | Replacement ratio, lifting cost | Reserves, regulatory permits |
| **광고 / 미디어** | Impressions, MAU, watch time | CPM, CPC, ARPU | Engagement, fill rate | Content cost, talent |

산업이 결정되면 본 표에서 해당 row를 골라 Phase 2의 Task 2.2에 적용.

---

## Verification (이 프로세스로 도출한 CAGR이 신뢰할 만한가)

1. **두 모델 격차**: TD CAGR과 BU CAGR이 ±10% 이내로 수렴하는가
2. **외부 비교**: 애널리스트 컨센서스 CAGR과 ±5%p 이내인가, 격차가 있다면 설명 가능한가
3. **체크리스트 8개**: Phase 3.3의 모든 sanity check를 통과하는가
4. **민감도**: CAGR이 핵심 가정 1–2개에 과도하게 의존하지 않는가
5. **추적 가능성**: 모든 숫자가 가정 패널·1차 소스로 역추적되는가
6. **재현성**: 다른 분석가가 같은 가정으로 같은 CAGR을 산출할 수 있는가

위 6개를 모두 충족하면 추정의 신뢰도를 외부에 방어할 수 있는 수준으로 본다.

---

## 핵심 파일 (작성 예정)

- `00_assumption_pane.xlsx` — 단일 가정 패널 (거시·산업·회사)
- `01_market_topdown.xlsx` — TD 모델
- `02_company_bottomup.xlsx` — BU 모델 (산업별 template 적용)
- `03_reconciliation.xlsx` — 격차 분해, sanity check, sensitivity
- `04_data_inventory.xlsx` — 출처·발행일·정의 메타데이터
- `report_executive_summary.md` — 최종 1-pager

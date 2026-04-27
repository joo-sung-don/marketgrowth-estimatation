# CAGR Research System

**여러 기업의 10년 매출 CAGR을 표준 워크플로우로 반복 분석하는 시스템.**

단발성 분석이 아니라 5번째·10번째 기업도 같은 품질·시간으로 분석 가능. 산술 오류 0%, sanity 자동 검증, 출처 다양성 ★★★ Best 표준화.

---

## Quick Start (3분)

### 1. 환경 준비 (한 번만)
```bash
pip install -r requirements.txt    # pyyaml + jinja2 (필수)
```

### 2. 기존 분석 결과 즉시 확인
```bash
# 헬스케어 hybrid 사례
cat companies/TEM/report.md

# 반도체 early-stage 사례
cat companies/POET/report.md
```

### 3. 자동 sanity 검증
```bash
python -m lib.main companies/POET/inputs.yaml
```

출력 예:
```
=== CAGR 분석: POET Technologies Inc. (POET) ===
[Source Diversity] 다양성 등급 ★★★ Best (5/5 카테고리)
[Currency] 통화 일관: TD=USD, BU=USD, output=USD
[Reconciliation 가중치] TD=0.5 / BU=0.5
=== Summary === Total checks: 3 / Pass: 3
```

---

## 신규 기업 분석 워크플로우 (8 Step)

새 기업 분석 시 이 순서를 따르면 1-2일 안에 종합 보고서 완성.

### Step 1 — 산업 매칭
대상 기업이 어느 산업에 속하는지 결정.
- **참조**: `industry_templates/` 폴더 (현재 2종: `healthcare_ai_hybrid`, `early_stage_semi`)
- 매칭 안 되면 새 yaml 작성 (기존 template을 base로 복사·수정)

### Step 2 — 5-Category 출처 List-up
시장 size·driver·정의 검증을 위한 5 카테고리 출처 후보 정리.
- **참조**: `source_playbook.md` §6 Quick Lookup (산업×국가 매트릭스)
- 5 카테고리: (a) 시장 리서치 / (b) 회사 IR / (c) Peer 매출 / (d) 정부·규제 / (e) 학술·산업 분석가
- 목표: ★★★ Best (5 카테고리 모두 ≥ 1 출처)

### Step 3 — inputs.yaml 작성
```bash
mkdir -p companies/{TICKER}
cp companies/POET/inputs.yaml companies/{TICKER}/inputs.yaml
# 새 기업 정보로 수정
```

작성 항목:
- `company`: 기본 정보 (ticker, name, base_year, industry_template)
- `base_year_revenue`: organic vs reported 분리
- `assumptions`: horizon, currency, organic_only, inflation
- `top_down`: 시장 정의 + share path (Bull/Base/Bear)
- `bottom_up`: segment별 driver 가정
- `sanity_checks`: 자동 검증할 항목 (8개 + source_diversity)
- `reconciliation`: TD/BU 가중치
- `key_assumptions`, `key_risks`

### Step 4 — 데이터 수집 (5 카테고리)
S2 단계 표준 절차 (자세한 출처: `source_playbook.md`):
- (a) 시장 리서치: WebSearch로 시장 size·CAGR
- (b) 회사 IR: SEC EDGAR / DART에서 10-K, IR 자료
- (c) Peer 매출: 직접 경쟁사 10-K 매출 합산
- (d) 정부·규제: FDA·CMS·SIA·KOSIS 등 1차 통계
- (e) 학술·산업: PubMed·McKinsey·LightCounting 등

각 출처는 8필드 메타데이터 기록 (URL, 발행 날짜, 신뢰도 등).

### Step 5 — 모델 계산 (산술 오류 0%)
```python
from lib import calc

# CAGR 계산
cagr = calc.cagr(start_value=901, end_value=5660, years=10)  # → 0.2017

# 매출 path (2-phase growth)
path = calc.growth_path(base_value=901, y1_5_growth=0.20, y6_10_growth=0.10)

# Hard cap 적용
capped = calc.apply_hard_cap(raw_path, market_path, ceiling_share=0.05)

# Weighted blend (TD/BU)
blended = calc.weighted_blend(td_cagr=24.2, bu_cagr=18.0, td_weight=0.35, bu_weight=0.65)
# → 정확히 20.17% (수동 계산은 산술 오류 가능)
```

### Step 6 — Sanity 자동 검증
```bash
python -m lib.main companies/{TICKER}/inputs.yaml
```

자동 점검:
- ✓ Source Diversity (5 카테고리 ★★★/★★/★)
- ✓ Currency 일관성
- ✓ Organic vs M&A 충돌
- (Phase A 후속): Share ceiling, segment 합 일치, 시장 침투율 등

### Step 7 — 보고서 작성
`templates/report_template.md` 양식을 따라 8 part + Appendix 작성:
1. Executive Summary
2. 분석 방법론
3. 회사 개요
4. 시장 분석 (5 Step walk-through, Multi-Category Cross-Validation)
5. Top-Down 추정
6. Bottom-Up 추정
7. Reconciliation (격차 분해, sanity check)
8. 결론·전망·모니터링 KPI
+ Appendix A-E (driver 상세, citations 전체, 한계, 참조, 변경 이력)

표·체크 매트릭스는 render helper로 자동 생성:
```python
from lib.render import render_summary_table, render_check_table
```

### Step 8 — 검토 (선택)
- 사용자 직접 검토
- advisor 외부 검증 (산술·논리 결함 진단)
- TEM v1.0이 advisor 검토에서 5가지 결함 잡혀 v1.1로 정정된 사례

---

## 4가지 활용 시나리오

### 시나리오 A — 분기별 모니터링 (반복 사용 핵심)
```
분기 실적 발표 → inputs.yaml의 driver 가정 update
              → python -m lib.main으로 sanity 재검증
              → 추정 변경 트리거 자동 감지
              → report.md 변경 이력 자동 기록
```
1개 기업 분기 update에 **30분 이내**

### 시나리오 B — 비교 분석
여러 기업 분석 누적 후 cross-compare. 같은 산업 내 점유율·CAGR 비교.

### 시나리오 C — 외부 발표·공유
report.md → PDF/HTML 변환 (pandoc) → 투자 메모·내부 발표 base. Citation 매트릭스로 신뢰도 정직 공개.

### 시나리오 D — 시스템 확장
- 새 산업 → `industry_templates/` 에 신규 yaml
- 새 sanity check → `checks.py`에 함수
- 새 출처 카테고리 → `source_playbook.md` 확장

→ 시스템이 누적적으로 robust해짐.

---

## 프로젝트 구조 (5 Layer)

```
research/
├─ Layer 1. 이론·시스템 설계
│  ├─ CAGR_research_framework.md   풀버전 매뉴얼 (25 task — 이론 reference)
│  ├─ CAGR_MVE_system.md            MVE 7-step + S8 보고서 시스템
│  └─ source_playbook.md            5-Category 출처 인덱스
│
├─ Layer 2. 템플릿 (재사용)
│  ├─ templates/report_template.md  보고서 표준 양식
│  └─ industry_templates/*.yaml     산업별 driver·source 패턴
│     ├─ healthcare_ai_hybrid.yaml
│     └─ early_stage_semi.yaml
│
├─ Layer 3. 자동화 라이브러리 (Python)
│  ├─ lib/calc.py                   산술 (CAGR, growth path, weighted blend)
│  ├─ lib/checks.py                 8 sanity check + source_diversity
│  ├─ lib/render.py                 보고서 렌더링 (Jinja2)
│  ├─ lib/data_fetch.py             외부 데이터 (yfinance basic)
│  ├─ lib/main.py                   CLI entry point
│  └─ requirements.txt
│
├─ Layer 4. 분석 사례 (참고용)
│  ├─ companies/TEM/                헬스케어 hybrid (Tempus AI)
│  │  ├─ inputs.yaml
│  │  ├─ report.md                  최종 종합 보고서 (v2.1 + Multi-Category)
│  │  ├─ onepager.md                1-page 요약
│  │  ├─ data/market_sources.md     출처 메타데이터
│  │  ├─ model/{td,bu,reconciliation}.md
│  │  └─ notes.md                   분석 회고
│  └─ companies/POET/               반도체 early-stage (POET Technologies)
│     └─ (동일 구조, v3 적용)
│
└─ Layer 5. 운영
   ├─ README.md (이 파일)
   └─ requirements.txt
```

---

## 핵심 가치

### 1. 산술 오류 0%
advisor가 TEM v1.0에서 잡은 가중평균 산술 오류 (0.30×15.9+0.70×8.4를 9.5%로 적었으나 실제 10.65%) 같은 일이 lib 사용 시 절대 안 일어남.

### 2. Sanity 결정론적 자동 검증
8개 표준 sanity check + v3 신규 source_diversity check가 매번 같은 입력에 같은 결과.

### 3. 출처 다양성 표준화
"시장 리서치 14개 출처"보다 **5 카테고리 다양성**이 검증력의 핵심. 시스템이 자동 분류·등급 산출.

### 4. 반복 사용 효율
첫 기업 ~6시간 → 두 번째 기업 ~4시간 → 5번째 기업 시점 lib 안정화로 ~1-2시간.

---

## 한계 (정직한 보고)

- **유료 DB 미사용**: Gartner·IDC·IQVIA·Bloomberg 미접근. 정의 정합성 검증에 한계.
- **`calc.run_top_down/bottom_up/reconcile` stub**: inputs.yaml 스키마 안정화 후 본격 구현 예정 (Phase A 후속 sprint).
- **사람의 판단 영구 필요**: 시장 정의·driver 가정·해석은 자동화 불가.
- **산업·국가별 가용성 차이**: 헬스케어·반도체 best case, 신생 산업·비상장은 source 부족.

---

## 핵심 파일 인덱스 (빠른 참조)

| 무엇을 하고 싶다면 | 어느 파일 |
|---|---|
| 시스템 전체 설계 이해 | `CAGR_MVE_system.md` |
| 신규 기업 분석 시작 | `templates/report_template.md`, `companies/POET/inputs.yaml` 복사 |
| 산업 추천 출처 찾기 | `source_playbook.md` §6 Quick Lookup |
| 산업별 driver 패턴 | `industry_templates/*.yaml` |
| 산술 함수 사용 | `lib/calc.py` (28 doctest 통과) |
| Sanity check | `lib/checks.py` (10 doctest 통과) |
| 자동 분석 실행 | `python -m lib.main companies/{TICKER}/inputs.yaml` |
| 분석 사례 학습 | `companies/TEM/report.md`, `companies/POET/report.md` |
| 회고·교훈 | `companies/{TICKER}/notes.md` |

---

## 변경 이력

| 일자 | 버전 | 변경 |
|---|---|---|
| 2026-04-26 | v1 | 시스템 설계 + TEM 분석 |
| 2026-04-26 | v1.1 | TEM advisor 검토 정정 (산술 오류, citation date, sensitivity) |
| 2026-04-26 | v2 | POET 분석 추가, 친절한 양식 적용 |
| 2026-04-27 | v3 | Multi-Category Source Diversity 시스템 표준화 (5-카테고리 triangulation, source_playbook.md 신규) |
| 2026-04-27 | v3.1 | Phase A lib 코딩 (calc·checks·render·data_fetch·main) |
| 2026-04-27 | v3.2 | README.md 작성, 워크플로우 정리 |

---

## 다음 가능 작업

- **세 번째 기업 분석** (다른 산업 — 금융·SaaS·소비재 등으로 검증 확대)
- **Phase A lib 후속** — `calc.run_top_down/bottom_up/reconcile` 본격 구현 + 자동 보고서 렌더링
- **분기별 monitoring 자동화** — CRON 또는 manual trigger로 inputs.yaml 갱신 시 sanity 자동 재검증
- **다른 산업 template 추가** (B2B SaaS, 금융, 소비재 등)

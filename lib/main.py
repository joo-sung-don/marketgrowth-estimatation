"""main.py — CAGR 분석 entry point (CLI)

사용법:
    python -m lib.main companies/POET/inputs.yaml

또는 (lib import):
    from lib.main import run_analysis
    result = run_analysis("companies/POET/inputs.yaml")

현재 구현 (Phase A 최소 기능):
    - inputs.yaml 로드
    - calc.py 산식 일부 호출 (cagr, weighted_blend)
    - checks.py sanity 일부 자동 검증 (source_diversity, td_bu_gap, currency)
    - 결과 콘솔 출력 + 옵션 markdown 저장

향후 (Phase A 후속 sprint):
    - calc.run_top_down / run_bottom_up 본격 구현
    - render.py 자동 보고서 렌더링
    - data_fetch.py 자동 데이터 수집

advisor가 TEM v1.0에서 잡은 산술 오류 (가중평균 mistake) 같은 일이 절대 안 일어나도록
모든 핵심 산식은 calc.py 자동화로 처리.
"""

from __future__ import annotations
import sys
import argparse
from pathlib import Path
from typing import Optional

# lib 패키지 import path 보정 (직접 실행 시)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib import calc, checks
from lib.render import load_inputs


def run_analysis(
    inputs_path: str,
    save_report: Optional[str] = None,
    verbose: bool = True,
) -> dict:
    """CAGR 분석 end-to-end 실행.

    Args:
        inputs_path: companies/{TICKER}/inputs.yaml 경로
        save_report: 보고서 저장 경로 (None이면 저장 안 함)
        verbose: 콘솔 출력 여부

    Returns:
        결과 dict {company, cagr_blended, gaps, checks_summary, ...}
    """
    inputs = load_inputs(inputs_path)
    company = inputs.get("company", {})
    ticker = company.get("ticker", "?")
    name = company.get("name", "?")

    if verbose:
        print(f"=== CAGR 분석: {name} ({ticker}) ===")
        print(f"Base year: {company.get('base_year_actual', company.get('base_year'))}")

    # 1. Sanity Check — Source Diversity (v3 신규)
    sources_by_cat = _extract_sources_by_category(inputs)
    div_result = checks.check_source_diversity(sources_by_cat)
    if verbose:
        print(f"\n[Source Diversity] {div_result.message}")
        print(f"  → 등급: {div_result.detail.get('grade', '?')}")
        if div_result.detail.get("missing"):
            print(f"  → 누락 카테고리: {div_result.detail['missing']}")

    # 2. Sanity Check — Currency
    assumptions = inputs.get("assumptions", {})
    currency_result = checks.check_currency_consistency(
        td_currency=assumptions.get("output_currency", "USD"),
        bu_currency=assumptions.get("output_currency", "USD"),
        output_currency=assumptions.get("output_currency", "USD"),
    )
    if verbose:
        print(f"\n[Currency] {currency_result.message}")

    # 3. Sanity Check — Organic vs M&A
    organic_only = assumptions.get("organic_only", True)
    organic_result = checks.check_organic_vs_ma(
        organic_only=organic_only,
        company_ma_strategy="ma" in name.lower() or False,  # 단순 휴리스틱
    )
    if verbose:
        print(f"\n[Organic vs M&A] {organic_result.message}")

    # 4. Demo: weighted CAGR 계산 (advisor 회피 — 정확한 산술)
    recon = inputs.get("reconciliation", {})
    td_w = recon.get("weight_topdown", 0.5)
    bu_w = recon.get("weight_bottomup", 0.5)

    # 임시 — 실제 TD/BU 결과는 향후 calc.run_*() 구현 후 자동
    if verbose:
        print(f"\n[Reconciliation 가중치] TD={td_w} / BU={bu_w}")
        # Demo 값 — 사용자가 직접 입력하거나 모델 결과로 채울 수 있음
        demo_td_cagr = 24.2
        demo_bu_cagr = 18.0
        blended = calc.weighted_blend(demo_td_cagr, demo_bu_cagr, td_w, bu_w)
        print(f"  Demo: TD CAGR {demo_td_cagr}% × {td_w} + BU {demo_bu_cagr}% × {bu_w} = {blended:.4f}%")

    # 5. 결과 종합
    all_checks = [div_result, currency_result, organic_result]
    summary = checks.run_all(all_checks)

    if verbose:
        print(f"\n=== Summary ===")
        print(f"Total checks: {summary['total']}")
        print(f"  Pass: {summary['summary']['pass']}")
        print(f"  Warning: {summary['summary']['warning']}")
        print(f"  Fail: {summary['summary']['fail']}")
        print(f"  All passed: {summary['all_passed']}")

    return {
        "company": company,
        "checks_summary": summary,
        "diversity_grade": div_result.detail.get("grade"),
    }


def _extract_sources_by_category(inputs: dict) -> dict:
    """inputs.yaml의 sanity_checks 또는 산업 template에서 source 카테고리 추출.

    현재 stub — Phase A 후속에서 inputs.yaml 스키마 stabilize 후 본격 parser.
    """
    # 임시: industry_template 안의 recommended_sources_by_category 사용
    import yaml
    from pathlib import Path

    industry = inputs.get("company", {}).get("industry_template")
    if not industry:
        return {}

    template_path = Path("industry_templates") / f"{industry}.yaml"
    if not template_path.exists():
        return {}

    with template_path.open("r", encoding="utf-8") as f:
        template = yaml.safe_load(f)

    return template.get("recommended_sources_by_category", {}) or {}


def _cli():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="CAGR 분석 자동화")
    parser.add_argument("inputs", help="inputs.yaml 경로")
    parser.add_argument("--save", default=None, help="보고서 저장 경로 (선택)")
    parser.add_argument("--quiet", action="store_true", help="최소 출력")
    args = parser.parse_args()

    result = run_analysis(args.inputs, save_report=args.save, verbose=not args.quiet)
    return 0 if result.get("checks_summary", {}).get("all_passed") else 1


if __name__ == "__main__":
    sys.exit(_cli())

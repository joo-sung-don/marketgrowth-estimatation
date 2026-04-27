"""checks.py — Sanity check 자동 검증 모듈

8개 표준 sanity check + v3 신규 source_diversity check.

각 check는 CheckResult를 반환:
    status: "pass" | "warning" | "fail" | "n/a"
    message: 사람 가독 메시지
    detail: 산출물 (수치, 격차 등)

전체 inputs.yaml에 정의된 sanity_checks 섹션을 읽어 자동 적용 가능.

advisor가 TEM v1.0에서 잡은 결함들 (산술 오류, citation date fabrication, sanity 5
계산 오류) 같은 일이 반복되지 않도록 결정론적으로 검증.
"""

from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Sequence


@dataclass
class CheckResult:
    """Sanity check 결과 표준 데이터 구조."""
    name: str
    status: str  # "pass" | "warning" | "fail" | "n/a"
    message: str
    detail: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)

    @property
    def passed(self) -> bool:
        return self.status == "pass"


# ====================================================================
# 1. 점유율 ceiling
# ====================================================================
def check_share_ceiling(
    share_path: Sequence[float],
    ceiling: float,
    scenario_name: str = "scenario",
) -> CheckResult:
    """점유율 path가 ceiling을 초과하지 않는지 검증.

    Examples:
        >>> r = check_share_ceiling([0.0033, 0.0231], 0.05, "Base")
        >>> r.status
        'pass'
        >>> r2 = check_share_ceiling([0.0033, 0.0594], 0.05, "Bull raw")
        >>> r2.status
        'fail'
    """
    max_share = max(share_path)
    if max_share <= ceiling:
        return CheckResult(
            name=f"share_ceiling_{scenario_name}",
            status="pass",
            message=f"{scenario_name} max share {max_share:.4f} <= ceiling {ceiling:.4f}",
            detail={"max_share": max_share, "ceiling": ceiling, "scenario": scenario_name},
        )
    return CheckResult(
        name=f"share_ceiling_{scenario_name}",
        status="fail",
        message=f"{scenario_name} max share {max_share:.4f} EXCEEDS ceiling {ceiling:.4f} → Hard cap 적용 필요",
        detail={"max_share": max_share, "ceiling": ceiling, "scenario": scenario_name, "cap_required": True},
    )


# ====================================================================
# 2. Segment 합 일치
# ====================================================================
def check_segment_sum(
    segments_base: Dict[str, float],
    reported_total: float,
    tolerance: float = 0.05,
) -> CheckResult:
    """Segment base year 매출 합이 reported total과 일치하는지 검증.

    Examples:
        >>> r = check_segment_sum({"A": 380, "B": 165, "C": 40, "D": 250, "E": 66}, 901)
        >>> r.status
        'pass'
        >>> r2 = check_segment_sum({"A": 100, "B": 200}, 350)  # 격차 14%
        >>> r2.status
        'fail'
    """
    total = sum(segments_base.values())
    diff_pct = abs(total - reported_total) / reported_total if reported_total else 0
    if diff_pct <= tolerance:
        return CheckResult(
            name="segment_sum_match",
            status="pass",
            message=f"Segment 합 {total} ≈ reported {reported_total} (격차 {diff_pct:.2%})",
            detail={"sum": total, "reported": reported_total, "diff_pct": diff_pct, "tolerance": tolerance},
        )
    return CheckResult(
        name="segment_sum_match",
        status="fail",
        message=f"Segment 합 {total} != reported {reported_total} (격차 {diff_pct:.2%} > {tolerance:.2%})",
        detail={"sum": total, "reported": reported_total, "diff_pct": diff_pct, "tolerance": tolerance},
    )


# ====================================================================
# 3. 통화 일관성
# ====================================================================
def check_currency_consistency(
    td_currency: str,
    bu_currency: str,
    output_currency: str,
) -> CheckResult:
    """TD·BU·output 통화가 모두 일치하는지 검증.

    Examples:
        >>> check_currency_consistency("USD", "USD", "USD").status
        'pass'
        >>> check_currency_consistency("KRW", "USD", "USD").status
        'fail'
    """
    if td_currency == bu_currency == output_currency:
        return CheckResult(
            name="currency_consistency",
            status="pass",
            message=f"통화 일관: TD={td_currency}, BU={bu_currency}, output={output_currency}",
            detail={"td": td_currency, "bu": bu_currency, "output": output_currency},
        )
    return CheckResult(
        name="currency_consistency",
        status="fail",
        message=f"통화 mismatch: TD={td_currency}, BU={bu_currency}, output={output_currency} → 변환 필요",
        detail={"td": td_currency, "bu": bu_currency, "output": output_currency},
    )


# ====================================================================
# 4. FX·인플레이션 일관성
# ====================================================================
def check_fx_inflation_consistency(
    functional_currency: str,
    output_currency: str,
    has_fx_assumption: bool,
    has_inflation_assumption: bool,
    price_basis: str = "nominal",
) -> CheckResult:
    """FX·인플레이션 가정 일관성.

    - functional == output: FX 노출 없음, OK
    - functional != output: FX 가정 필수
    - nominal: 인플레이션 가정 권장
    - real: 인플레이션 가정 필수
    """
    issues = []
    if functional_currency != output_currency and not has_fx_assumption:
        issues.append(f"FX exposure ({functional_currency}→{output_currency}) but no FX assumption")
    if price_basis == "real" and not has_inflation_assumption:
        issues.append("Real basis but no inflation assumption")

    if not issues:
        return CheckResult(
            name="fx_inflation_consistency",
            status="pass",
            message=f"FX·인플레 일관: functional={functional_currency}, output={output_currency}, basis={price_basis}",
            detail={"functional": functional_currency, "output": output_currency, "basis": price_basis},
        )
    return CheckResult(
        name="fx_inflation_consistency",
        status="warning",
        message="; ".join(issues),
        detail={"issues": issues},
    )


# ====================================================================
# 5. 시장 침투율 한계
# ====================================================================
def check_market_penetration(
    units_at_year: float,
    global_units_at_year: float,
    ceiling: float = 0.20,
    label: str = "Bull",
) -> CheckResult:
    """Bull 시나리오 unit 침투율이 글로벌 시장 한계를 넘지 않는지 검증.

    advisor가 TEM v1.0 Sanity Check 5에서 잡은 산술 오류 회피 — 정확한 ASP·units 계산.

    Examples:
        >>> r = check_market_penetration(1_500_000, 10_000_000, 0.20, "Bull")
        >>> r.status
        'warning'
        >>> r2 = check_market_penetration(1_000_000, 20_000_000, 0.20, "Bull")
        >>> r2.status
        'pass'
    """
    if global_units_at_year <= 0:
        return CheckResult(
            name=f"market_penetration_{label}",
            status="n/a",
            message="global_units 데이터 없음",
            detail={},
        )
    penetration = units_at_year / global_units_at_year
    if penetration <= ceiling * 0.5:
        status = "pass"
        msg = f"{label} 침투율 {penetration:.2%} (ceiling {ceiling:.0%}의 절반 이내)"
    elif penetration <= ceiling:
        status = "warning"
        msg = f"{label} 침투율 {penetration:.2%} — borderline (ceiling {ceiling:.0%})"
    else:
        status = "fail"
        msg = f"{label} 침투율 {penetration:.2%} EXCEEDS ceiling {ceiling:.0%} — 비현실적"

    return CheckResult(
        name=f"market_penetration_{label}",
        status=status,
        message=msg,
        detail={"penetration": penetration, "units": units_at_year, "global": global_units_at_year, "ceiling": ceiling},
    )


# ====================================================================
# 6. 자원 제약 (Hard Cap vs Soft Cap)
# ====================================================================
def check_resource_constraints(constraints: List[dict]) -> CheckResult:
    """자원 제약 list 분석 → Hard cap 적용 필요 여부.

    constraints: list of {category: "Hard"|"Soft", binding: bool, ...}

    Hard + binding이 1개 이상이면 cap 적용 필수.
    """
    hard_binding = [c for c in constraints if c.get("category") == "Hard" and c.get("binding")]
    soft_warning = [c for c in constraints if c.get("category") == "Soft" and c.get("binding")]

    if hard_binding:
        return CheckResult(
            name="resource_constraints",
            status="fail",
            message=f"{len(hard_binding)} Hard cap binding — 산식 cap 적용 필수: {[c.get('name') for c in hard_binding]}",
            detail={"hard_binding": hard_binding, "soft_warning": soft_warning},
        )
    if soft_warning:
        return CheckResult(
            name="resource_constraints",
            status="warning",
            message=f"{len(soft_warning)} Soft cap binding — ramp risk 명시 (cap 안 함): {[c.get('name') for c in soft_warning]}",
            detail={"soft_warning": soft_warning},
        )
    return CheckResult(
        name="resource_constraints",
        status="pass",
        message="자원 제약 모두 통과",
        detail={"constraints_checked": len(constraints)},
    )


# ====================================================================
# 7. Base year cycle
# ====================================================================
def check_base_year_cycle(
    base_year: int,
    cycle_normal: bool,
    notes: str = "",
) -> CheckResult:
    """Base year가 cycle peak/trough 아닌 정상 구간인지.

    cycle_normal=True면 pass. False면 warning + 주의 사용.
    """
    if cycle_normal:
        return CheckResult(
            name="base_year_cycle",
            status="pass",
            message=f"Base year {base_year} cycle 정상",
            detail={"base_year": base_year, "cycle_normal": True},
        )
    return CheckResult(
        name="base_year_cycle",
        status="warning",
        message=f"Base year {base_year} cycle 비정상 (peak/trough 또는 pre-commercial). 주의: {notes}",
        detail={"base_year": base_year, "cycle_normal": False, "notes": notes},
    )


# ====================================================================
# 8. Organic vs M&A 일관성
# ====================================================================
def check_organic_vs_ma(
    organic_only: bool,
    company_ma_strategy: bool,
    notes: str = "",
) -> CheckResult:
    """Organic 추정과 회사 M&A 전략 충돌 점검.

    organic_only=True + company_ma_strategy=True → warning (충돌)
    """
    if organic_only and company_ma_strategy:
        return CheckResult(
            name="organic_vs_ma",
            status="warning",
            message=f"Organic 추정 vs 회사 M&A 표명 충돌. 본 추정은 organic만 — M&A 시 위로 +alpha. {notes}",
            detail={"organic_only": True, "ma_strategy": True, "notes": notes},
        )
    return CheckResult(
        name="organic_vs_ma",
        status="pass",
        message=f"Organic vs M&A 일관 (organic_only={organic_only}, ma_strategy={company_ma_strategy})",
        detail={"organic_only": organic_only, "ma_strategy": company_ma_strategy},
    )


# ====================================================================
# 9. v3 신규 — Source Diversity (5-Category)
# ====================================================================
def check_source_diversity(sources_by_category: Dict[str, List[str]]) -> CheckResult:
    """5 카테고리 출처 분포 → 다양성 등급 산출.

    sources_by_category: {
        "a_market_research": ["[S6]", "[S7]", ...],
        "b_company_ir": ["[S1]", ...],
        "c_peer_revenue": [...],
        "d_government_regulatory": [...],
        "e_academic_industry": [...],
    }

    등급:
        ★★★ Best: 5 카테고리 모두 ≥ 1 → pass, sensitivity ±20-25%
        ★★ Good: 3-4 카테고리 → pass (warning), sensitivity ±30-40%
        ★ Caution: 1-2 카테고리만 → warning, sensitivity ±50%

    Examples:
        >>> sbc = {"a_market_research": ["[S1]"], "b_company_ir": ["[S2]"], "c_peer_revenue": ["[S3]"], "d_government_regulatory": ["[S4]"], "e_academic_industry": ["[S5]"]}
        >>> r = check_source_diversity(sbc)
        >>> r.status
        'pass'
        >>> r.detail["grade"]
        '★★★ Best'
        >>> sbc2 = {"a_market_research": ["[S1]", "[S2]"]}
        >>> r2 = check_source_diversity(sbc2)
        >>> r2.detail["grade"]
        '★ Caution'
    """
    expected_categories = {
        "a_market_research", "b_company_ir", "c_peer_revenue",
        "d_government_regulatory", "e_academic_industry"
    }
    populated = {k for k, v in sources_by_category.items() if v and len(v) >= 1}
    n_categories = len(populated & expected_categories)

    if n_categories >= 5:
        grade = "★★★ Best"
        sensitivity = "±20-25%"
        status = "pass"
    elif n_categories >= 3:
        grade = "★★ Good"
        sensitivity = "±30-40%"
        status = "pass"
    else:
        grade = "★ Caution"
        sensitivity = "±50%"
        status = "warning"

    missing = expected_categories - populated
    return CheckResult(
        name="source_diversity",
        status=status,
        message=f"다양성 등급 {grade} ({n_categories}/5 카테고리). Sensitivity {sensitivity}.",
        detail={
            "grade": grade,
            "n_categories": n_categories,
            "populated": sorted(populated),
            "missing": sorted(missing),
            "sensitivity": sensitivity,
            "total_sources": sum(len(v) for v in sources_by_category.values()),
        },
    )


# ====================================================================
# 10. TD-BU Gap (Reconciliation)
# ====================================================================
def check_td_bu_gap(
    td_value: float,
    bu_value: float,
    threshold: float = 0.25,
    scenario_name: str = "scenario",
) -> CheckResult:
    """TD-BU 격차가 임계값 이내인지 검증.

    Hybrid 기업은 ±25% 권장 (TEM 케이스), 단일 segment는 ±10% 가능.

    Examples:
        >>> r = check_td_bu_gap(700, 675, threshold=0.10, scenario_name="Base")
        >>> r.status
        'pass'
        >>> r2 = check_td_bu_gap(7902, 4728, threshold=0.10, scenario_name="Base")
        >>> r2.status
        'fail'
        >>> r3 = check_td_bu_gap(7902, 4728, threshold=0.50, scenario_name="Base")
        >>> r3.status
        'pass'
    """
    if td_value == 0:
        return CheckResult(name=f"td_bu_gap_{scenario_name}", status="n/a", message="td_value zero", detail={})
    gap = (bu_value - td_value) / td_value
    abs_gap = abs(gap)
    if abs_gap <= threshold:
        status = "pass"
        msg = f"{scenario_name} 격차 {gap:.1%} (이내 {threshold:.1%})"
    else:
        status = "fail"
        msg = f"{scenario_name} 격차 {gap:.1%} EXCEEDS ±{threshold:.1%} → variance decomposition 필요"
    return CheckResult(
        name=f"td_bu_gap_{scenario_name}",
        status=status,
        message=msg,
        detail={"td": td_value, "bu": bu_value, "gap_pct": gap, "threshold": threshold},
    )


# ====================================================================
# Orchestration
# ====================================================================
def run_all(checks_to_run: List[CheckResult]) -> Dict[str, Any]:
    """모든 check 결과 → summary.

    Args:
        checks_to_run: list of CheckResult (각각 함수 호출 결과)

    Returns:
        {"results": [...], "summary": {pass: N, warning: N, fail: N, n/a: N}, "all_passed": bool}
    """
    summary = {"pass": 0, "warning": 0, "fail": 0, "n/a": 0}
    for r in checks_to_run:
        summary[r.status] = summary.get(r.status, 0) + 1
    return {
        "results": [r.to_dict() for r in checks_to_run],
        "summary": summary,
        "all_passed": summary["fail"] == 0,
        "total": len(checks_to_run),
    }


if __name__ == "__main__":
    import doctest
    results = doctest.testmod(verbose=False)
    print(f"checks.py doctests: {results.attempted} run, {results.failed} failed")

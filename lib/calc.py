"""calc.py — CAGR·growth path·share path·weighted blend 산술 모듈

advisor가 TEM v1.0에서 잡은 산술 오류(가중평균 계산 실수) 같은 일이 절대 안 일어나도록
모든 산식을 결정론적으로 자동화.

핵심 함수:
    cagr: CAGR 계산 (start, end, years → rate)
    growth_path: 2-phase growth (Y1-5 explicit + Y6-10 fade) → 연도별 path
    revenue_from_volume_price: Units × ASP per unit → revenue path
    revenue_from_market_share: Market × share path → revenue path
    aggregate_segments: 여러 segment 매출 합산
    weighted_blend: TD/BU 가중평균
    apply_hard_cap: market share ceiling 기반 cap 적용
    revenue_to_cagr_table: 시나리오별 매출 path → CAGR 테이블
"""

from __future__ import annotations
from typing import List, Dict, Optional, Sequence


def cagr(start_value: float, end_value: float, years: int) -> float:
    """CAGR (Compound Annual Growth Rate) 계산.

    Args:
        start_value: base year value (양수)
        end_value: end year value (양수)
        years: 기간 (양수 정수)

    Returns:
        CAGR (소수, 예: 0.20 = 20%)

    Examples:
        >>> round(cagr(901, 5660, 10), 4)
        0.2017
        >>> round(cagr(1.07, 200, 10), 4)
        0.6872
    """
    if start_value <= 0 or end_value <= 0:
        raise ValueError(f"CAGR은 양수 값에만 적용. start={start_value}, end={end_value}")
    if years <= 0:
        raise ValueError(f"years는 양수. years={years}")
    return (end_value / start_value) ** (1 / years) - 1


def growth_path(
    base_value: float,
    y1_5_growth: float,
    y6_10_growth: float,
    horizon: int = 10,
    explicit_phase: int = 5,
) -> List[float]:
    """2-phase growth: explicit phase + fade phase → 연도별 매출 path.

    Year 0 = base_value (포함됨)
    Year 1 ~ explicit_phase: y1_5_growth 적용
    Year explicit_phase+1 ~ horizon: y6_10_growth 적용

    Args:
        base_value: Year 0 (base year) 값
        y1_5_growth: explicit phase 연 성장률 (소수, 예: 0.18 = 18%)
        y6_10_growth: fade phase 연 성장률
        horizon: 총 forecast 기간 (default 10)
        explicit_phase: explicit phase 길이 (default 5)

    Returns:
        길이 horizon+1 (Year 0 포함) list of float

    Examples:
        >>> path = growth_path(100.0, 0.20, 0.10, horizon=10, explicit_phase=5)
        >>> len(path)
        11
        >>> round(path[0], 2)
        100.0
        >>> round(path[5], 2)
        248.83
        >>> round(path[10], 2)
        400.75
    """
    if horizon < explicit_phase:
        raise ValueError(f"horizon({horizon}) < explicit_phase({explicit_phase})")

    path = [base_value]
    for year in range(1, horizon + 1):
        rate = y1_5_growth if year <= explicit_phase else y6_10_growth
        path.append(path[-1] * (1 + rate))
    return path


def revenue_from_volume_price(
    volume_path: Sequence[float],
    price_path: Sequence[float],
) -> List[float]:
    """매출 = Units × ASP per unit (연도별 product).

    Args:
        volume_path: 연도별 출하 단위 (e.g. units shipped)
        price_path: 연도별 ASP per unit
        두 path 길이 동일해야 함.

    Returns:
        매출 path

    Examples:
        >>> revenue_from_volume_price([30000, 250000, 450000], [1200, 1400, 1500])
        [36000000, 350000000, 675000000]
    """
    if len(volume_path) != len(price_path):
        raise ValueError(
            f"volume_path({len(volume_path)}) != price_path({len(price_path)})"
        )
    return [v * p for v, p in zip(volume_path, price_path)]


def revenue_from_market_share(
    market_path: Sequence[float],
    share_path: Sequence[float],
) -> List[float]:
    """Top-Down 매출 = Market × Share path.

    Args:
        market_path: 연도별 시장 size (단위 동일, 보통 USD bn)
        share_path: 연도별 점유율 (소수, 예: 0.05 = 5%)
        두 path 길이 동일해야 함.

    Returns:
        매출 path (단위는 market_path와 동일)
    """
    if len(market_path) != len(share_path):
        raise ValueError(
            f"market_path({len(market_path)}) != share_path({len(share_path)})"
        )
    return [m * s for m, s in zip(market_path, share_path)]


def linear_share_path(
    start_share: float,
    end_share: float,
    horizon: int = 10,
) -> List[float]:
    """Linear interpolation으로 점유율 path 생성 (Year 0 ~ Year horizon).

    Args:
        start_share: Year 0 점유율 (소수)
        end_share: Year horizon 점유율 (소수)
        horizon: 기간 (default 10)

    Returns:
        길이 horizon+1 list

    Examples:
        >>> path = linear_share_path(0.0327, 0.06, horizon=10)
        >>> len(path)
        11
        >>> round(path[0], 4)
        0.0327
        >>> round(path[10], 4)
        0.06
        >>> round(path[5], 4)  # midpoint
        0.0464
    """
    if horizon <= 0:
        raise ValueError(f"horizon must be positive, got {horizon}")
    step = (end_share - start_share) / horizon
    return [start_share + step * t for t in range(horizon + 1)]


def aggregate_segments(segments: Dict[str, Sequence[float]]) -> List[float]:
    """Segment별 매출 path를 합산 → total 매출 path.

    Args:
        segments: {segment_name: revenue_path} dict
        모든 path는 길이 동일해야 함.

    Returns:
        합산 매출 path

    Examples:
        >>> segs = {"A": [100, 110, 120], "B": [50, 55, 60]}
        >>> aggregate_segments(segs)
        [150, 165, 180]
    """
    if not segments:
        raise ValueError("segments is empty")
    lengths = {len(p) for p in segments.values()}
    if len(lengths) > 1:
        raise ValueError(f"segments have inconsistent lengths: {lengths}")
    n = lengths.pop()
    return [sum(segments[name][t] for name in segments) for t in range(n)]


def weighted_blend(
    td_value: float,
    bu_value: float,
    td_weight: float,
    bu_weight: float,
) -> float:
    """TD와 BU 가중평균.

    advisor가 TEM v1.0에서 잡은 산술 오류 (0.30×15.9 + 0.70×8.4 = 9.5%로 적었으나
    실제 10.65%) 같은 일이 절대 안 일어나도록 자동화.

    Args:
        td_value: TD 추정값 (CAGR or 매출 등)
        bu_value: BU 추정값
        td_weight: TD 가중치 (0~1)
        bu_weight: BU 가중치 (0~1)
        합 = 1.0이어야 함 (tolerance 0.001)

    Returns:
        가중평균값

    Examples:
        >>> round(weighted_blend(15.9, 8.4, 0.30, 0.70), 2)
        10.65
        >>> round(weighted_blend(24.2, 18.0, 0.35, 0.65), 2)
        20.17
        >>> round(weighted_blend(29.9, 26.6, 0.40, 0.60), 2)
        27.92
    """
    if abs(td_weight + bu_weight - 1.0) > 0.001:
        raise ValueError(
            f"가중치 합 ≠ 1.0: td={td_weight}, bu={bu_weight}, sum={td_weight+bu_weight}"
        )
    return td_value * td_weight + bu_value * bu_weight


def gap_pct(td_value: float, bu_value: float) -> float:
    """TD-BU 격차 비율 = (BU - TD) / TD.

    음수면 BU가 TD보다 작음 (TD가 더 큼).
    절대값 0.10 = ±10%.

    Args:
        td_value: TD 값
        bu_value: BU 값

    Returns:
        격차 비율 (소수)

    Examples:
        >>> round(gap_pct(7902, 4728), 4)
        -0.4017
        >>> round(gap_pct(700, 675), 4)
        -0.0357
        >>> round(gap_pct(200, 200), 4)
        0.0
    """
    if td_value == 0:
        raise ValueError("td_value cannot be zero (격차 비율 정의 불가)")
    return (bu_value - td_value) / td_value


def apply_hard_cap(
    raw_revenue_path: Sequence[float],
    market_path: Sequence[float],
    ceiling_share: float,
) -> List[float]:
    """매출 path에 share ceiling × market 기반 hard cap 적용.

    각 연도별로 raw 매출이 (ceiling × market)을 초과하면 cap 값으로 누름.

    Args:
        raw_revenue_path: 캡 적용 전 매출 path
        market_path: 연도별 시장 size (단위는 raw와 동일해야 함)
        ceiling_share: 점유율 ceiling (소수, e.g. 0.05 = 5%)
        두 path 길이 동일.

    Returns:
        cap 적용된 매출 path

    Examples:
        >>> raw = [60, 300, 1800]
        >>> market = [3780, 4760, 30270]  # silicon photonics market
        >>> apply_hard_cap(raw, market, 0.05)
        [60, 238.0, 1513.5]
    """
    if len(raw_revenue_path) != len(market_path):
        raise ValueError(
            f"raw({len(raw_revenue_path)}) != market({len(market_path)})"
        )
    if not 0 < ceiling_share <= 1:
        raise ValueError(f"ceiling_share must be in (0, 1], got {ceiling_share}")
    capped = []
    for raw, market in zip(raw_revenue_path, market_path):
        cap_value = market * ceiling_share
        capped.append(min(raw, cap_value))
    return capped


def revenue_to_cagr_table(
    scenarios: Dict[str, Sequence[float]],
    base_year: int = 2025,
) -> Dict[str, Dict[str, float]]:
    """시나리오별 매출 path → CAGR 테이블.

    Args:
        scenarios: {"bear": path, "base": path, "bull": path}
        각 path[0]는 base_year 매출.
        base_year: int (label용)

    Returns:
        {scenario: {"start": ..., "end": ..., "cagr_full": ..., "cagr_explicit": ...}}
        cagr_full = base year ~ end year (Y0 → YN)
        cagr_explicit = Y1 → YN (commercial year base 사용 시)

    Examples:
        >>> sc = {"base": [901, 1083, 1301, 1564, 1879, 2258, 2714, 3261, 3920, 4710, 5660]}
        >>> result = revenue_to_cagr_table(sc, base_year=2025)
        >>> round(result["base"]["cagr_full"], 4)
        0.2017
        >>> round(result["base"]["cagr_explicit"], 4)
        0.2017
    """
    out = {}
    for name, path in scenarios.items():
        n = len(path) - 1  # forecast years
        if n < 1:
            raise ValueError(f"{name} path too short ({len(path)})")
        out[name] = {
            "start_value": path[0],
            "end_value": path[-1],
            "cagr_full": cagr(path[0], path[-1], n),
            "cagr_explicit": cagr(path[1], path[-1], n - 1) if n >= 2 and path[1] > 0 else None,
            "start_year": base_year,
            "end_year": base_year + n,
        }
    return out


def implied_market_share(revenue: float, market: float) -> float:
    """현재 점유율 = revenue / market.

    Args:
        revenue: 회사 매출
        market: 시장 size (단위 동일)

    Returns:
        점유율 (소수)
    """
    if market <= 0:
        raise ValueError(f"market must be positive, got {market}")
    return revenue / market


# ====================================================================
# High-level orchestration (inputs.yaml 기반 end-to-end 실행)
# ====================================================================

def run_top_down(inputs: dict) -> dict:
    """inputs.yaml의 top_down 섹션 → TD 매출 path + CAGR.

    inputs.yaml 구조 (예: TEM):
        top_down:
            approach_b_segment_markets:
                genomics_market: {value_2025_usd_bn, cagr, share_path: {bear/base/bull}}
                data_market: {...}

    Returns:
        {
            "scenarios": {"bear": revenue_path, "base": ..., "bull": ...},
            "cagr_table": {...},
            "details": {segment-level breakdowns}
        }

    NOTE: 실제 inputs.yaml 스키마가 stabilize되면 더 robust한 parser 필요.
          현재는 minimum viable parser.
    """
    # TODO Phase A 후속: inputs.yaml 스키마 안정화 후 구체 구현
    raise NotImplementedError("run_top_down: inputs.yaml 스키마 안정화 후 구현 예정")


def run_bottom_up(inputs: dict) -> dict:
    """inputs.yaml의 bottom_up 섹션 → BU 매출 path + CAGR."""
    # TODO Phase A 후속
    raise NotImplementedError("run_bottom_up: inputs.yaml 스키마 안정화 후 구현 예정")


def reconcile(td_result: dict, bu_result: dict, recon_config: dict) -> dict:
    """TD + BU → blended 결과.

    recon_config:
        weight_topdown: 0.5 (or 시나리오별 dict)
        weight_bottomup: 0.5
    """
    # TODO Phase A 후속
    raise NotImplementedError("reconcile: 스키마 안정화 후 구현")


if __name__ == "__main__":
    # Quick smoke test
    import doctest
    results = doctest.testmod(verbose=False)
    print(f"calc.py doctests: {results.attempted} run, {results.failed} failed")

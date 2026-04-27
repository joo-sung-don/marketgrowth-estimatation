"""render.py — inputs.yaml + 모델 결과 → report.md 자동 생성

Jinja2 템플릿(`templates/report_template.md`)을 사용해 보고서 자동 렌더링.
Phase A 최소 기능: 핵심 placeholder 채움. Phase B에서 더 풍부한 양식 자동화.

사용 예시:
    inputs = load_inputs("companies/POET/inputs.yaml")
    td_result = ...  # calc.run_top_down(inputs)
    bu_result = ...
    blended = ...
    checks_summary = ...

    md = render_report(
        inputs=inputs,
        td=td_result,
        bu=bu_result,
        blended=blended,
        checks=checks_summary,
        template_path="templates/report_template.md",
    )
    save("companies/POET/report_auto.md", md)
"""

from __future__ import annotations
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

try:
    import yaml
except ImportError:
    print("ERROR: pyyaml 필요. `pip install pyyaml`", file=sys.stderr)
    raise

try:
    from jinja2 import Environment, FileSystemLoader, select_autoescape
except ImportError:
    print("ERROR: jinja2 필요. `pip install jinja2`", file=sys.stderr)
    raise


def load_inputs(inputs_path: str) -> dict:
    """inputs.yaml 로드 → dict.

    Args:
        inputs_path: 파일 경로 (str or Path)

    Returns:
        파싱된 dict (회사·assumptions·top_down·bottom_up·sanity_checks·reconciliation·key_assumptions·key_risks 등)
    """
    p = Path(inputs_path)
    if not p.exists():
        raise FileNotFoundError(f"inputs.yaml 없음: {p}")
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_industry_template(template_name: str, base_dir: str = "industry_templates") -> dict:
    """industry_templates/{name}.yaml 로드.

    Examples:
        load_industry_template("healthcare_ai_hybrid")
        → 헬스케어 AI hybrid template dict
    """
    p = Path(base_dir) / f"{template_name}.yaml"
    if not p.exists():
        raise FileNotFoundError(f"산업 template 없음: {p}")
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def render_report(
    inputs: dict,
    td: dict = None,
    bu: dict = None,
    blended: dict = None,
    checks: dict = None,
    template_path: str = "templates/report_template.md",
    extra_context: Optional[dict] = None,
) -> str:
    """Jinja2 템플릿 기반 보고서 렌더링.

    Args:
        inputs: load_inputs() 결과
        td/bu/blended/checks: 모델 결과 dict (없으면 빈 dict)
        template_path: 템플릿 파일
        extra_context: 추가 변수 (template에서 {{ var }} 참조)

    Returns:
        렌더링된 markdown 문자열

    Note:
        현재 report_template.md는 Jinja2 변수 placeholder가 풍부하지만 일부는
        markdown 안의 {{ }}가 의도된 placeholder일 수도, literal 표시일 수도 있음.
        Phase A 최소 기능: 안전하게 partial render — template 변수 미정의 시
        원본 문자열 유지 (StrictUndefined 안 씀).
    """
    template_path = Path(template_path)
    if not template_path.exists():
        raise FileNotFoundError(f"템플릿 없음: {template_path}")

    env = Environment(
        loader=FileSystemLoader(str(template_path.parent)),
        autoescape=select_autoescape(disabled_extensions=("md",)),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template(template_path.name)

    context = {
        "company": inputs.get("company", {}),
        "assumptions": inputs.get("assumptions", {}),
        "key_assumptions": inputs.get("key_assumptions", []),
        "key_risks": inputs.get("key_risks", []),
        "td": td or {},
        "bu": bu or {},
        "blended": blended or {},
        "checks": checks or {},
        "report_date": _today_iso(),
    }
    if extra_context:
        context.update(extra_context)

    return template.render(**context)


def save_report(content: str, output_path: str) -> Path:
    """렌더링 결과를 파일에 저장."""
    p = Path(output_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def render_summary_table(scenarios_cagr: Dict[str, Dict[str, float]]) -> str:
    """시나리오별 CAGR 테이블 markdown 생성 (간단 helper).

    scenarios_cagr 형식: {"bear": {"end_value": 200, "cagr_full": 0.687}, ...}

    Returns:
        markdown 표 문자열

    Examples:
        >>> tbl = render_summary_table({
        ...     "bear": {"end_value": 200, "cagr_full": 0.687},
        ...     "base": {"end_value": 688, "cagr_full": 0.907},
        ... })
        >>> "Bear" in tbl
        True
        >>> "68.7%" in tbl
        True
    """
    lines = ["| 시나리오 | End Revenue ($M) | CAGR |", "|---|---|---|"]
    label_map = {"bear": "Bear", "base": "**Base**", "bull": "Bull"}
    for key in ["bear", "base", "bull"]:
        if key not in scenarios_cagr:
            continue
        s = scenarios_cagr[key]
        end = s.get("end_value", "?")
        cagr_pct = s.get("cagr_full", 0) * 100
        end_str = f"{end:,.0f}" if isinstance(end, (int, float)) else str(end)
        lines.append(f"| {label_map[key]} | ${end_str} | {cagr_pct:.1f}% |")
    return "\n".join(lines)


def render_check_table(check_results: list) -> str:
    """Sanity check 결과 list → markdown 표.

    check_results: list of CheckResult.to_dict() 결과
    """
    lines = ["| 항목 | 상태 | 메모 |", "|---|---|---|"]
    status_emoji = {"pass": "✓", "warning": "⚠", "fail": "❌", "n/a": "—"}
    for r in check_results:
        name = r.get("name", "?")
        status = r.get("status", "?")
        msg = r.get("message", "")
        # markdown 안전화: pipe 이스케이프
        msg_safe = msg.replace("|", "\\|")
        lines.append(f"| {name} | {status_emoji.get(status, status)} | {msg_safe} |")
    return "\n".join(lines)


def _today_iso() -> str:
    """오늘 날짜 ISO format (YYYY-MM-DD)."""
    from datetime import date
    return date.today().isoformat()


if __name__ == "__main__":
    import doctest
    results = doctest.testmod(verbose=False)
    print(f"render.py doctests: {results.attempted} run, {results.failed} failed")

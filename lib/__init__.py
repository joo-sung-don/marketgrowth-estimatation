"""CAGR Estimation System — 자동화 모듈

기업 매출 10년 CAGR 추정 시스템의 자동화 라이브러리.

모듈:
    calc: CAGR·growth path·share path·weighted blend 산술
    checks: 8개 sanity check + source_diversity 자동 검증
    render: inputs.yaml + 모델 결과 → report.md 자동 생성 (Jinja2)
    data_fetch: yfinance 등 외부 데이터 자동 수집 (Phase A 후순위)

사용 예시:
    from lib import calc, checks, render

    # 1. inputs.yaml 로드
    inputs = render.load_inputs("companies/POET/inputs.yaml")

    # 2. 모델 계산
    td = calc.run_top_down(inputs)
    bu = calc.run_bottom_up(inputs)
    blended = calc.reconcile(td, bu, inputs["reconciliation"])

    # 3. Sanity check
    check_results = checks.run_all(inputs, td, bu, blended)

    # 4. 보고서 렌더링
    report = render.render_report(inputs, td, bu, blended, check_results)

자세한 시스템 설계: CAGR_MVE_system.md
"""

__version__ = "0.1.0-alpha"

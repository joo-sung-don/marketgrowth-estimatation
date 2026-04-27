"""data_fetch.py — 외부 데이터 자동 수집 (Phase A 후순위)

회고 결과 (notes.md): 데이터 수집은 자동화 효과가 생각보다 작음 — 회사 사업보고서·IR
발표 텍스트는 LLM 추출 + 사람 검증 필요. 본 모듈은 yfinance 기본만 우선 구현.

Phase A 함수:
    fetch_yfinance_basic: 글로벌 시세·요약 재무 (티커 → annual revenue, market cap)

Phase B/C 추가 예정:
    fetch_dart_financials: 한국 DART 공시
    fetch_sec_edgar: SEC EDGAR 10-K segment
    fetch_imf_weo: IMF 거시 변수
    fetch_ecos_fx: 한국은행 환율
"""

from __future__ import annotations
import sys
from typing import Optional, Dict, Any


def fetch_yfinance_basic(ticker: str) -> Dict[str, Any]:
    """yfinance로 기본 회사 정보·재무 수집.

    Args:
        ticker: 티커 (예: "TEM", "POET", "035420.KS")

    Returns:
        {
            "ticker": ...,
            "name": ...,
            "market_cap": ...,
            "annual_revenue_history": {year: revenue},
            "currency": ...,
            "sector": ...,
            "industry": ...,
        }

    Note:
        yfinance 설치 필요: `pip install yfinance`
        네트워크 호출 — 캐시·rate limit 고려 (Phase B에서 캐싱).
    """
    try:
        import yfinance as yf
    except ImportError:
        return {"error": "yfinance 미설치. `pip install yfinance` 후 재시도"}

    try:
        t = yf.Ticker(ticker)
        info = t.info
        income = t.income_stmt  # 최근 4년 손익계산서
        revenue_history = {}
        if income is not None and "Total Revenue" in income.index:
            for col in income.columns:
                year = col.year if hasattr(col, "year") else str(col)
                revenue_history[year] = float(income.loc["Total Revenue", col])

        return {
            "ticker": ticker,
            "name": info.get("shortName") or info.get("longName"),
            "market_cap": info.get("marketCap"),
            "annual_revenue_history": revenue_history,
            "currency": info.get("currency", "USD"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "country": info.get("country"),
            "exchange": info.get("exchange"),
        }
    except Exception as e:
        return {"error": f"yfinance 호출 실패: {e}"}


def fetch_dart_financials(corp_code: str, year: int) -> Dict[str, Any]:
    """한국 DART 공시 자동 수집 (Phase C — 미구현)."""
    return {"error": "Phase C 예정 — OpenDartReader 구현 필요"}


def fetch_sec_edgar(cik: str, form: str = "10-K") -> Dict[str, Any]:
    """SEC EDGAR XBRL parsing (Phase C — 미구현)."""
    return {"error": "Phase C 예정 — sec-api 또는 edgartools 구현 필요"}


def fetch_imf_weo(country: str, indicator: str = "NGDP_RPCH") -> Dict[str, Any]:
    """IMF World Economic Outlook 데이터 (Phase B — 미구현)."""
    return {"error": "Phase B 예정 — pandas-datareader 또는 IMF API"}


if __name__ == "__main__":
    # Smoke test (yfinance 미설치 환경 OK)
    print("data_fetch.py — Phase A (yfinance only)")
    result = fetch_yfinance_basic("TEM")
    if "error" in result:
        print(f"  ⚠ {result['error']}")
    else:
        print(f"  ✓ {result.get('name')} ({result.get('ticker')})")

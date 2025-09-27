from fastapi import FastAPI, Query
import httpx
import pandas as pd
from datetime import datetime
from fastapi.responses import JSONResponse

app = FastAPI(title="Finance Analyzer - Backend (FastAPI)")

BINANCE_KLINES = "https://api.binance.com/api/v3/klines"
BINANCE_TICKER = "https://api.binance.com/api/v3/ticker/price"

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/prices")
async def prices(symbol: str = Query("BTCUSDT"), limit: int = Query(100)):
    """Fetch recent klines for a symbol from Binance (candlesticks)."""
    params = {"symbol": symbol, "interval": "1h", "limit": limit}
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(BINANCE_KLINES, params=params)
        r.raise_for_status()
        data = r.json()
    # convert to simple structure
    rows = []
    for k in data:
        rows.append({
            "open_time": k[0],
            "open": k[1],
            "high": k[2],
            "low": k[3],
            "close": k[4],
            "volume": k[5]
        })
    return {"symbol": symbol, "klines": rows}

@app.get("/ticker")
async def ticker(symbol: str = Query("BTCUSDT")):
    params = {"symbol": symbol}
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(BINANCE_TICKER, params=params)
        r.raise_for_status()
        data = r.json()
    return data

@app.get("/portfolio")
def portfolio(entries: str = Query(...)):
    """Compute average cost and P/L.
       entries should be a comma-separated list of amt:price pairs, e.g. '0.1:50000,0.2:30000'
    """
    try:
        pairs = [p for p in entries.split(",") if p.strip()]
        total_qty = 0.0
        total_cost = 0.0
        for p in pairs:
            qty, price = p.split(":")
            qty = float(qty)
            price = float(price)
            total_qty += qty
            total_cost += qty * price
        avg_cost = total_cost / total_qty if total_qty>0 else 0.0
        return {"total_quantity": total_qty, "total_cost": total_cost, "average_cost": avg_cost}
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": "invalid entries format. use qty:price,qty:price", "detail": str(e)})

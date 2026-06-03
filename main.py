#!/usr/bin/env python3
"""Solana Whale Tracker — Monitor large SOL transfers."""
import requests, json, sys, time
from datetime import datetime

SOLANA_RPC = 'https://api.mainnet-beta.solana.com'
WHALE_THRESHOLD_SOL = 1000  # Track transfers > 1000 SOL

KNOWN_WHALES = {
    'Binance': '5tzFkiKscXHK5ZXCGbXZxdw7gTGrDm2JRXHSyqEKKBXV',
    'Coinbase': 'H8sMJSCQxfKiFTCfDR3DUMLPwcRbM6jL6kG2FwmJFNfm',
    'FTX': '9WzDXwBbmkg8ZTbNMqUxvQRAyrZzDsGYdLVL9zYtAWWM',
}

def get_recent_transactions(wallet, limit=5):
    """Get recent transactions for a wallet."""
    payload = {
        'jsonrpc': '2.0',
        'method': 'getSignaturesForAddress',
        'params': [wallet, {'limit': limit}],
        'id': 1
    }
    try:
        resp = requests.post(SOLANA_RPC, json=payload, timeout=15)
        if resp.status_code == 200:
            return resp.json().get('result', [])
    except:
        pass
    return []

def get_sol_price():
    """Get SOL price."""
    try:
        resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd', timeout=10)
        return resp.json().get('solana', {}).get('usd', 0)
    except:
        return 0

if __name__ == '__main__':
    print(f"🐋 Solana Whale Tracker")
    print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    sol_price = get_sol_price()
    if sol_price:
        print(f"SOL: ${sol_price:,.2f}")
    print()
    
    for name, wallet in KNOWN_WHALES.items():
        txs = get_recent_transactions(wallet, 3)
        print(f"📍 {name}")
        for tx in txs[:3]:
            sig = tx.get('signature', '')[:20] + '...'
            slot = tx.get('slot', 0)
            status = '✅' if tx.get('err') is None else '❌'
            print(f"  {status} {sig} (slot: {slot})")
        print()
        time.sleep(1)

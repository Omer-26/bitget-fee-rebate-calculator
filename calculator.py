"""Bitget fee + 20% referral rebate calculator (referral code CASHBACK).

Usage:
    python calculator.py 10000 futures taker
    python calculator.py 5000 spot maker
"""
import sys

RATES = {
    "futures": {"maker": 0.0002, "taker": 0.0006},
    "spot": {"maker": 0.0010, "taker": 0.0010},
}
REBATE = 0.20


def round_trip(notional, market="futures", side="taker"):
    fee = notional * RATES[market][side]
    total = fee * 2  # open + close
    rebate = total * REBATE
    return fee, total, rebate, total - rebate


if __name__ == "__main__":
    notional = float(sys.argv[1]) if len(sys.argv) > 1 else 10000
    market = sys.argv[2] if len(sys.argv) > 2 else "futures"
    side = sys.argv[3] if len(sys.argv) > 3 else "taker"
    fee, total, rebate, net = round_trip(notional, market, side)
    print(f"Notional:      {notional:,.2f} USDT ({market}, {side})")
    print(f"Fee per side:  {fee:,.2f} USDT")
    print(f"Total fees:    {total:,.2f} USDT")
    print(f"20% rebate:    {rebate:,.2f} USDT")
    print(f"Net fees:      {net:,.2f} USDT")

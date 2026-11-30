# Bitget Fee Rebate Calculator (referral code CASHBACK)

Work out what you pay in Bitget trading fees and what comes back
with a 20% referral rebate.

## Formula

```
fee    = notional × fee_rate
rebate = eligible_fee × 0.20
```

## Run it

```
python calculator.py 10000 futures taker
python calculator.py 5000 spot maker
```

## Standard Bitget rates (before VIP / BGB discounts)

| Market  | Maker | Taker |
|---------|-------|-------|
| Futures | 0.02% | 0.06% |
| Spot    | 0.10% | 0.10% |

## Example: 10,000 USDT futures round trip, taker both sides

| Step       | Amount     |
|------------|------------|
| Open fee   | 6.00 USDT  |
| Close fee  | 6.00 USDT  |
| Total fees | 12.00 USDT |
| 20% rebate | 2.40 USDT  |
| Net fees   | 9.60 USDT  |

## Getting the rebate

Register with referral code **CASHBACK**:
https://partner.bitget.site/bg/c3zpyuhm

The code must be entered at sign-up. Rebates are paid the next
day to your Spot Wallet. Funding, withdrawal and liquidation
charges are not included.

> Disclosure: the link is an affiliate link. Not financial advice.

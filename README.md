# Bitget Fee & Rebate Calculator

A lightweight Python calculator for estimating Bitget spot and futures trading fees, round-trip costs, and potential savings with the 20% trading fee rebate associated with referral code **CASHBACK**.

Developed by [Cryptange](https://cryptange.com), an AI-powered cryptocurrency exchange discovery and comparison platform.

## Features

- Calculate spot and futures trading fees.
- Compare maker and taker fees.
- Calculate potential 20% fee cashback.
- Estimate opening and closing trading costs.
- No external dependencies or API keys required.

## Bitget Trading Fees

| Trading Type | Maker Fee | Taker Fee |
|---|---:|---:|
| Spot | 0.10% | 0.10% |
| Futures | 0.02% | 0.06% |

These are the fee assumptions used by the calculator. Actual fees may vary.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Omer-26/bitget-fee-rebate-calculator.git
cd bitget-fee-rebate-calculator
```

Run the calculator:

```bash
python calculator.py 10000 futures taker
```

## Example Calculation

For a 10,000 USDT futures trade using taker orders:

| Description | Amount |
|---|---:|
| Opening fee | 6.00 USDT |
| Closing fee | 6.00 USDT |
| Total trading fees | 12.00 USDT |
| Estimated 20% cashback | 2.40 USDT |
| Net trading fees | 9.60 USDT |

## Bitget Referral Code

**Referral Code: CASHBACK**

The calculator assumes a 20% trading fee rebate. Actual cashback depends on account eligibility, referral conditions and applicable exchange terms.

Read the complete guide:

[Bitget Referral Code CASHBACK – Fees, Cashback and Rewards](https://cryptange.com/learn/bitget-referral-code-cashback)

## Bitget 6,200 USDT Welcome Bonus

Bitget advertises welcome rewards of up to 6,200 USDT. These rewards may require deposits, trading volume and completion of specific tasks.

Some rewards may be trading vouchers rather than withdrawable cash. The advertised maximum is not guaranteed.

## Useful Resources

- [Crypto Exchange Fee Calculator](https://cryptange.com/crypto-exchange-fee-calculator)
- [Bitget Referral Code and Cashback Guide](https://cryptange.com/learn/bitget-referral-code-cashback)
- [Cryptange – AI Crypto Exchange Finder](https://cryptange.com)
- [Bitget Official Website](https://www.bitget.com)

## Limitations

The calculator does not include funding fees, spreads, slippage, withdrawal fees or differences in opening and closing trade values.

Fee rates and cashback percentages are illustrative assumptions, not live verified rates.

## Disclaimer and Affiliate Disclosure

This is an independent educational project and is not affiliated with or endorsed by Bitget.

Cryptange may receive affiliate compensation from eligible referrals. Nothing in this repository constitutes financial advice.

## Contributing

Issues, suggestions and pull requests are welcome.

---

Developed by [Cryptange](https://cryptange.com).

**Your exchange. AI matched.**

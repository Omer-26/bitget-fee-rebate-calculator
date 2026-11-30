Bitget Fee & Rebate Calculator
A lightweight Python calculator for estimating Bitget spot and futures trading fees, round-trip costs, and potential savings from a 20% trading fee rebate associated with referral code CASHBACK.
Built by Cryptange, an AI-powered crypto exchange discovery and comparison platform.
Features
Calculate spot and futures maker or taker fees.
Estimate opening and closing fees for a trade.
Calculate a potential 20% fee rebate and net trading costs.
Run locally with Python 3, without additional dependencies or API keys.
Getting started
Clone the repository:
git clone https://github.com/Omer-26/bitget-fee-rebate-calculator.git
cd bitget-fee-rebate-calculator
Run the calculator:
python calculator.py 10000 futures taker
Arguments: notional market side. The supported markets are spot and futures; the supported order types are maker and taker. Notional is expressed in USDT. Running without arguments uses 10,000 USDT, futures and taker fees.
Example output
Notional:      10,000.00 USDT (futures, taker)
Fee per side:  6.00 USDT
Total fees:    12.00 USDT
20% rebate:    2.40 USDT
Net fees:      9.60 USDT
Trading fee assumptions
These are the rates hardcoded in the calculator, not a live fee feed.
Market
Maker
Taker
Spot
0.10%
0.10%
Futures
0.02%
0.06%
Actual fees may differ depending on VIP tier, trading pair, promotional terms and account eligibility. The calculator assumes equal opening and closing notionals and the same fee rate on both sides. Funding fees, spreads, slippage and withdrawal fees are excluded.
How the rebate works
The calculator applies an assumed 20% rebate to the total trading fees, not to the trade's notional value.
Fee per side = trade notional × fee rate
Round-trip fees = fee per side × 2
Estimated rebate = round-trip fees × 20%
Net fees = round-trip fees − estimated rebate
Referral code: CASHBACK
The rebate is an illustrative assumption. Actual cashback depends on the applicable referral offer, eligibility and exchange terms. It is not guaranteed for every account or trade.
What about the 6,200 USDT welcome bonus?
Welcome rewards are separate from trading fee rebates. Advertised maximum rewards may require deposits, trading volumes or other qualifying activities, and some rewards may be vouchers or non-withdrawable trading bonuses rather than cash. This script does not calculate welcome bonus eligibility or value.
Further reading
Crypto exchange fee calculator
Bitget referral code and cashback guide
Compare crypto exchanges on Cryptange
Bitget official website
Disclaimer and affiliate disclosure
This independent educational tool is not affiliated with or endorsed by Bitget. Estimates are not financial advice. Always check the exchange's current fees, referral terms and regional eligibility before trading.
Cryptange may receive affiliate compensation from eligible referrals through links or referral codes featured on its website.
Contributing
Issues and pull requests are welcome, especially for fee updates, calculation improvements and additional tests.

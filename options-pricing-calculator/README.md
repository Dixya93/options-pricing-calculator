# Black-Scholes Options Pricing & Greeks Calculator

A Python implementation of the Black-Scholes model that prices European call/put
options and computes the full Greeks suite (Delta, Gamma, Vega, Theta, Rho),
visualized across a range of strike prices.

![Greeks Dashboard](outputs/options_greeks_dashboard.png)

## How it works

- Implements closed-form Black-Scholes pricing and Greek derivations from
  scratch using NumPy and SciPy — no external pricing libraries.
- Sweeps strike price across 50 points spanning 40% in-the-money to 40%
  out-of-the-money to trace how each Greek behaves with moneyness.
- Renders a 4-panel dashboard (Delta, Gamma, Vega, Theta) comparing calls
  and puts side by side.

## Key results

- ATM call price (spot = strike = 100, 1yr expiry, 6% rate, 25% vol): **12.85**
- Delta: 0.64 | Gamma: 0.015 | Vega: 0.37 | Theta: -0.021/day | Rho: 0.51

## Limitations

This runs on a single synthetic base case rather than live option-chain data,
since the build environment didn't have market data API access. To validate
against real prices, pull live spot/strike/IV for a liquid ticker (e.g. via
yFinance) and pass them into `black_scholes()` — the function is
parameterized to take any inputs directly.

## Run it

```bash
pip install -r requirements.txt
python black_scholes.py
```

"""
Black-Scholes Options Pricing & Greeks Calculator
--------------------------------------------------
Computes theoretical European option prices and the full Greeks suite
(Delta, Gamma, Vega, Theta, Rho), then sweeps strike price to visualize
how each Greek behaves across moneyness (ITM -> ATM -> OTM).
"""

import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt


def black_scholes(S, K, T, r, sigma, option_type="call"):
    """Price a European option and return its Greeks."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
        delta = norm.cdf(d1)
        theta = (-(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))
                 - r * K * np.exp(-r * T) * norm.cdf(d2)) / 365
        rho = K * T * np.exp(-r * T) * norm.cdf(d2) / 100
    else:  # put
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
        delta = norm.cdf(d1) - 1
        theta = (-(S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T))
                 + r * K * np.exp(-r * T) * norm.cdf(-d2)) / 365
        rho = -K * T * np.exp(-r * T) * norm.cdf(-d2) / 100

    gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
    vega = S * norm.pdf(d1) * np.sqrt(T) / 100  # per 1% vol move

    return {"price": price, "delta": delta, "gamma": gamma,
            "vega": vega, "theta": theta, "rho": rho}


if __name__ == "__main__":
    # Base case: at-the-money call, 1 year to expiry
    S0, T, r, sigma = 100, 1.0, 0.06, 0.25
    strikes = np.linspace(60, 140, 50)  # sweep 40% ITM -> 40% OTM

    calls = [black_scholes(S0, K, T, r, sigma, "call") for K in strikes]
    puts = [black_scholes(S0, K, T, r, sigma, "put") for K in strikes]

    base = black_scholes(S0, S0, T, r, sigma, "call")
    print(f"ATM Call Price: {base['price']:.2f}")
    print(f"Delta: {base['delta']:.4f}  Gamma: {base['gamma']:.4f}  "
          f"Vega: {base['vega']:.4f}  Theta: {base['theta']:.4f}  Rho: {base['rho']:.4f}")

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    metrics = [("delta", "Delta"), ("gamma", "Gamma"), ("vega", "Vega"), ("theta", "Theta")]

    for ax, (key, label) in zip(axes.flat, metrics):
        ax.plot(strikes, [c[key] for c in calls], label="Call", color="#2563eb")
        ax.plot(strikes, [p[key] for p in puts], label="Put", color="#dc2626")
        ax.axvline(S0, color="gray", linestyle="--", linewidth=1, label="Spot (ATM)")
        ax.set_title(f"{label} vs Strike")
        ax.set_xlabel("Strike Price (K)")
        ax.set_ylabel(label)
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("/mnt/user-data/outputs/options_greeks_dashboard.png", dpi=150)
    print("Saved dashboard to options_greeks_dashboard.png")

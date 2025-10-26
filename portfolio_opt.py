import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt

# 1) Download historical price data
tickers = ['SPY', 'BND', 'GLD', 'QQQ', 'VTI']
end_date = datetime.today()
start_date = end_date - timedelta(days=5*365)

prices = pd.DataFrame()
for t in tickers:
    data = yf.download(t, start=start_date, end=end_date, progress=False)
    prices[t] = data['Close']  # yfinance now returns adjusted prices in 'Close'

# 2) Compute daily log returns and remove missing values
log_returns = np.log(prices / prices.shift(1)).dropna()

# 3) Annualize mean returns and covariance matrix
cov_matrix = log_returns.cov() * 252
mean_returns = log_returns.mean() * 252
risk_free_rate = 0.02  # 2% annual risk-free rate

# 4) Define portfolio functions
def standard_deviation(weights, cov_matrix):
    return float(np.sqrt(weights.T @ cov_matrix @ weights))

def expected_return(weights, mean_returns):
    return float(np.dot(weights, mean_returns))

def sharpe_ratio(weights, mean_returns, cov_matrix, rf):
    vol = standard_deviation(weights, cov_matrix)
    if vol == 0:
        return np.nan
    return (expected_return(weights, mean_returns) - rf) / vol

def neg_sharpe_ratio(weights, mean_returns, cov_matrix, rf):
    sr = sharpe_ratio(weights, mean_returns, cov_matrix, rf)
    return -sr if np.isfinite(sr) else 1e6

# 5) Set optimization constraints and parameters
n = len(tickers)
constraints_sum1 = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}  # weights must sum to 1
bounds = [(0, 0.4)] * n  # each asset between 0% and 40%
initial_weights = np.array([1/n] * n)

# 6) Run optimization 
# A) Maximize Sharpe ratio
res_ms = minimize(
    neg_sharpe_ratio,
    initial_weights,
    args=(mean_returns.values, cov_matrix.values, risk_free_rate),
    method='SLSQP',
    bounds=bounds,
    constraints=constraints_sum1,
    options={'maxiter': 1000}
)
if not res_ms.success:
    print("Max Sharpe optimization warning:", res_ms.message)
w_ms = res_ms.x

# B) Min-Variance (minimize volatility with sum=1)
res_mv = minimize(
    lambda w: standard_deviation(w, cov_matrix.values),
    initial_weights,
    method='SLSQP',
    bounds=bounds,
    constraints=constraints_sum1,
    options={'maxiter': 1000}
)
if not res_mv.success:
    print("Min-Var optimization warning:", res_mv.message)
w_mv = res_mv.x

# C) Target-Return (e.g., 8%/year), then minimize volatility
mu_vals = mean_returns.values
mu_min, mu_max = float(mu_vals.min()), float(mu_vals.max())
target_ret = 0.08
# Make sure target is feasible within [mu_min, mu_max]
target_ret = float(np.clip(target_ret, mu_min + 1e-6, mu_max - 1e-6))
constraints_target = [
    constraints_sum1,
    {'type': 'eq', 'fun': lambda w, mu=mu_vals, tr=target_ret: np.dot(w, mu) - tr}
]
res_tr = minimize(
    lambda w: standard_deviation(w, cov_matrix.values),
    initial_weights,
    method='SLSQP',
    bounds=bounds,
    constraints=constraints_target,
    options={'maxiter': 1000}
)
if not res_tr.success:
    print("Target-Return optimization warning:", res_tr.message)
w_tr = res_tr.x

# 8) Display optimal weights and performance metrics
def summarize(name, w):
    mu = expected_return(w, mu_vals)
    sig = standard_deviation(w, cov_matrix.values)
    sr  = (mu - risk_free_rate) / sig if sig > 0 else np.nan
    print(f"=== {name} ===")
    for t, ww in zip(tickers, w):
        print(f"{t}: {ww:.4f}")
    print(f"Expected Return: {mu:.4f} | Volatility: {sig:.4f} | Sharpe: {sr:.4f}\n")
    return mu, sig, sr

mu_ms, sig_ms, sr_ms = summarize("Max Sharpe", w_ms)
mu_mv, sig_mv, sr_mv = summarize("Min Variance", w_mv)
mu_tr, sig_tr, sr_tr = summarize(f"Target Return ({target_ret:.2%})", w_tr)

# 9) Weights – 3 charts side by side (NO plt.show here)
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
titles  = ['Max Sharpe', 'Min Variance', f'Target Return ({target_ret:.0%})']
weights = [w_ms, w_mv, w_tr]

for ax, title, w in zip(axes, titles, weights):
    ax.bar(tickers, w)
    ax.set_title(f"Weights – {title}")
    ax.set_xlabel('Assets'); ax.set_ylabel('Weight')
    ax.set_ylim(0, 0.45)

plt.tight_layout()

# 10) Efficient Frontier (new figure)
mu_vals = mean_returns.values
cov_vals = cov_matrix.values
mu_min, mu_max = float(mu_vals.min()), float(mu_vals.max())
targets = np.linspace(mu_min, mu_max, 60)

ef_ret, ef_vol = [], []
for tr in targets:
    cons = [
        {'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
        {'type': 'eq', 'fun': lambda w, mu=mu_vals, tr=tr: np.dot(w, mu) - tr}
    ]
    sol = minimize(lambda w: np.sqrt(w @ cov_vals @ w),
                   x0=np.array([1/len(tickers)]*len(tickers)),
                   method='SLSQP', bounds=[(0,0.4)]*len(tickers),
                   constraints=cons, options={'maxiter': 500})
    if sol.success:
        ef_ret.append(tr)
        ef_vol.append(np.sqrt(sol.x @ cov_vals @ sol.x))

plt.figure(figsize=(8, 6))
plt.plot(ef_vol, ef_ret, linewidth=2, label='Efficient Frontier')
plt.scatter(*[np.sqrt(w_ms @ cov_vals @ w_ms), np.dot(w_ms, mu_vals)], s=70, label='Max Sharpe')
plt.scatter(*[np.sqrt(w_mv @ cov_vals @ w_mv), np.dot(w_mv, mu_vals)], s=70, label='Min Variance')
plt.scatter(*[np.sqrt(w_tr @ cov_vals @ w_tr), np.dot(w_tr, mu_vals)], s=70, label=titles[2])
plt.xlabel('Volatility (annualized)')
plt.ylabel('Expected Return (annualized)')
plt.title('Efficient Frontier (Long-only, bounds 0–40%)')
plt.legend()
plt.tight_layout()

plt.show()

# Save the three weight bar charts (tripanel)
fig.savefig('weights_tripanel.png', dpi=150, bbox_inches='tight')

# Save the efficient frontier graph
plt.gcf().savefig('efficient_frontier.png', dpi=150, bbox_inches='tight')
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock_market_data.csv")

def load_data(filepath=DATA_FILE):
    raw = np.genfromtxt(filepath, delimiter=",", skip_header=1, dtype=str)
    dates = raw[:, 0]
    tickers = raw[:, 1]
    unique_tickers = np.unique(tickers)
    unique_dates = np.unique(dates)
    prices = raw[:, 2:6].astype(np.float64) # Open, High, Low, Close
    volume = raw[:, 6].astype(np.float64)
    returns = raw[:, 7].astype(np.float64)
    volatility = raw[:, 8].astype(np.float64)
    ticker_dict = {}
    for t in unique_tickers:
        mask = (tickers == t)
        ticker_dict[t] = {
            "dates": dates[mask],
            "open": prices[mask, 0],
            "high": prices[mask, 1],
            "low": prices[mask, 2],
            "close": prices[mask, 3],
            "volume": volume[mask],
            "returns": returns[mask],
            "volatility": volatility[mask]
        }
    return {
        "dates": dates, "tickers": tickers, "unique_tickers": unique_tickers,
        "unique_dates": unique_dates, "prices": prices, "volume": volume,
        "returns": returns, "volatility": volatility, "ticker_dict": ticker_dict
    }

def task_computation(data):
    out = []
    out.append("=== 1. COMPUTATION WITH NUMPY ===")
    t = "AAPL"
    close = data["ticker_dict"][t]["close"]
    high = data["ticker_dict"][t]["high"]
    low = data["ticker_dict"][t]["low"]
    spread = high - low
    out.append(f"Stock: {t} | Total Records: {len(close)}")
    out.append(f"Price Spread (High - Low) First 5 Days:\n{np.round(spread[:5], 2)}")
    log_returns = np.log(close[1:] / close[:-1])
    out.append(f"Log Returns First 5 Days:\n{np.round(log_returns[:5], 4)}")
    cum_returns = np.cumprod(1 + data["ticker_dict"][t]["returns"]) - 1
    out.append(f"Cumulative Return at End of Period: {cum_returns[-1]:.4%}")
    k = 5
    sma_5 = np.convolve(close, np.ones(k)/k, mode='valid')
    out.append(f"5-Day Simple Moving Average (SMA) First 5 Windows:\n{np.round(sma_5[:5], 2)}")
    return "\n".join(out)

def task_aggregations(data):
    out = []
    out.append("=== 2. AGGREGATIONS ===")
    tickers = data["unique_tickers"]
    header = f"{'Ticker':<8}{'Mean Close':<12}{'Std Dev':<10}{'Min Price':<11}{'Max Price':<11}{'Median':<10}{'Total Vol (M)':<14}{'95% VaR':<10}"
    out.append(header)
    out.append("-" * len(header))
    for t in tickers:
        c = data["ticker_dict"][t]["close"]
        v = data["ticker_dict"][t]["volume"]
        r = data["ticker_dict"][t]["returns"]
        mean_c = np.mean(c)
        std_c = np.std(c)
        min_c = np.min(c)
        max_c = np.max(c)
        med_c = np.median(c)
        tot_v = np.sum(v) / 1e6
        var_95 = np.percentile(r, 5)
        out.append(f"{t:<8}{mean_c:<12.2f}{std_c:<10.2f}{min_c:<11.2f}{max_c:<11.2f}{med_c:<10.2f}{tot_v:<14.2f}{var_95:<10.4f}")
    out.append(f"\nOverall Market Mean Volatility: {np.mean(data['volatility']):.4f}")
    out.append(f"Overall Market Peak-to-Peak (PTP) Volume: {np.ptp(data['volume'])/1e6:.2f}M")
    return "\n".join(out)

def task_computation_arrays(data):
    out = []
    out.append("=== 3. COMPUTATION ON ARRAYS (BROADCASTING & LINEAR ALGEBRA) ===")
    tickers = data["unique_tickers"]
    close_matrix = np.column_stack([data["ticker_dict"][t]["close"] for t in tickers])
    out.append(f"Close Price Matrix Shape (Days x Tickers): {close_matrix.shape}")
    min_p = np.min(close_matrix, axis=0)
    max_p = np.max(close_matrix, axis=0)
    norm_prices = (close_matrix - min_p) / (max_p - min_p)
    out.append("Min-Max Normalized Prices (First 3 Days across Tickers):\n" + str(np.round(norm_prices[:3], 3)))
    returns_matrix = np.column_stack([data["ticker_dict"][t]["returns"] for t in tickers])
    mean_r = np.mean(returns_matrix, axis=0)
    std_r = np.std(returns_matrix, axis=0)
    z_scores = (returns_matrix - mean_r) / std_r
    out.append("Z-Score Standardized Returns (First 3 Days):\n" + str(np.round(z_scores[:3], 3)))
    cov_matrix = np.cov(returns_matrix, rowvar=False)
    corr_matrix = np.corrcoef(returns_matrix, rowvar=False)
    out.append("Correlation Matrix across Tickers (" + ", ".join(tickers) + "):\n" + str(np.round(corr_matrix, 2)))
    return "\n".join(out)

def task_comparisons_masks(data):
    out = []
    out.append("=== 4. COMPARISONS, MASKS, AND BOOLEAN ARRAYS ===")
    returns = data["returns"]
    volume = data["volume"]
    tickers = data["tickers"]
    dates = data["dates"]
    bullish_mask = returns > 0
    out.append(f"Total Trading Sessions: {len(returns)}")
    out.append(f"Positive Return Sessions (returns > 0): {np.count_nonzero(bullish_mask)} ({np.mean(bullish_mask):.1%})")
    vol_mean = np.mean(volume)
    vol_spike_mask = volume > 1.4 * vol_mean
    out.append(f"Volume Spike Sessions (> 1.4x Mean): {np.count_nonzero(vol_spike_mask)}")
    combo_mask = (returns > 0.015) & (volume > vol_mean)
    out.append(f"High-Gain + High-Volume Breakouts: {np.count_nonzero(combo_mask)}")
    breakout_indices = np.where(combo_mask)[0]
    out.append(f"Breakout Occurrences (Date, Ticker, Return, Volume):")
    for idx in breakout_indices[:5]:
        out.append(f"  {dates[idx]} | {tickers[idx]:<5} | Return: {returns[idx]:+.2%} | Vol: {volume[idx]/1e6:.1f}M")
    any_negative = np.any(returns < -0.02)
    all_positive_vol = np.all(volume > 0)
    out.append(f"Any Single-Day Drop > 2%?: {any_negative}")
    out.append(f"All Trading Volumes Strictly Positive?: {all_positive_vol}")
    return "\n".join(out)

def task_fancy_indexing(data):
    out = []
    out.append("=== 5. FANCY INDEXING ===")
    tickers = data["unique_tickers"]
    close_matrix = np.column_stack([data["ticker_dict"][t]["close"] for t in tickers])
    idx_subset = np.array([0, 1, 4])
    selected_tickers = tickers[idx_subset]
    out.append(f"Selected Tickers via Fancy Indexing {idx_subset}: {list(selected_tickers)}")
    out.append("Prices for Selected Tickers (First 3 Days):\n" + str(np.round(close_matrix[:3, idx_subset], 2)))
    aapl_vol = data["ticker_dict"]["AAPL"]["volatility"]
    top_vol_idx = np.argsort(aapl_vol)[-3:]
    out.append(f"AAPL Top 3 Volatility Day Indices: {top_vol_idx}")
    out.append(f"Dates: {data['ticker_dict']['AAPL']['dates'][top_vol_idx]}")
    out.append(f"Volatility Values: {np.round(aapl_vol[top_vol_idx], 3)}")
    row_idx = np.array([0, 5, 10])
    col_idx = np.array([1, 2, 3])
    sampled = close_matrix[row_idx, col_idx]
    out.append(f"2D Coordinated Sampling close_matrix[{row_idx}, {col_idx}]: {np.round(sampled, 2)}")
    return "\n".join(out)

def task_sorting_arrays(data):
    out = []
    out.append("=== 6. SORTING ARRAYS ===")
    tickers = data["unique_tickers"]
    cum_returns = np.array([np.cumprod(1 + data["ticker_dict"][t]["returns"])[-1] - 1 for t in tickers])
    sorted_cum_returns = np.sort(cum_returns)[::-1]
    rank_indices = np.argsort(cum_returns)[::-1]
    ranked_tickers = tickers[rank_indices]
    out.append("Stock Ranking by Cumulative Performance (Best to Worst):")
    for rank, (t, r) in enumerate(zip(ranked_tickers, sorted_cum_returns), start=1):
        out.append(f"  #{rank}: {t:<6} -> Return: {r:+.2%}")
    tsla_returns = data["ticker_dict"]["TSLA"]["returns"]
    top2_part_idx = np.argpartition(tsla_returns, -2)[-2:]
    out.append(f"TSLA Top 2 Returns (Fast Partitioning without full sort): {np.round(tsla_returns[top2_part_idx], 4)}")
    return "\n".join(out)

def plot_visualizations(data, plot_type="line", ax=None):
    if ax is None:
        fig, ax = plt.subplots(figsize=(9, 5), facecolor="#0f172a")
    else:
        fig = ax.figure
    ax.clear()
    ax.set_facecolor("#1e293b")
    ax.tick_params(colors="#cbd5e1", labelsize=8)
    for spine in ax.spines.values():
        spine.set_color("#334155")
    if plot_type == "line":
        for t, color in zip(["AAPL", "NVDA", "MSFT", "TSLA"], ["#38bdf8", "#22c55e", "#f59e0b", "#ec4899"]):
            c = data["ticker_dict"][t]["close"]
            d = np.arange(len(c))
            ax.plot(d, c, label=f"{t} Close", color=color, linewidth=2)
            sma = np.convolve(c, np.ones(5)/5, mode='valid')
            ax.plot(d[4:], sma, linestyle="--", alpha=0.7, color=color, label=f"{t} 5-SMA")
        ax.set_title("Stock Price Trends & 5-Day Simple Moving Average", color="#f8fafc", fontsize=11, pad=10)
        ax.set_xlabel("Trading Session Index", color="#cbd5e1", fontsize=9)
        ax.set_ylabel("Price (USD)", color="#cbd5e1", fontsize=9)
        ax.legend(facecolor="#0f172a", edgecolor="#334155", labelcolor="#cbd5e1", fontsize=7, ncol=2)
        ax.grid(True, linestyle=":", alpha=0.3, color="#64748b")
    elif plot_type == "bar":
        tickers = data["unique_tickers"]
        vols = [np.sum(data["ticker_dict"][t]["volume"])/1e6 for t in tickers]
        colors = ["#38bdf8", "#22c55e", "#ec4899", "#f59e0b", "#a855f7", "#06b6d4"]
        bars = ax.bar(tickers, vols, color=colors, edgecolor="#0f172a", width=0.55)
        for b in bars:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width()/2., h + 5, f"{h:.1f}M", ha="center", va="bottom", color="#f8fafc", fontsize=8)
        ax.set_title("Total Cumulative Trading Volume by Stock (Millions)", color="#f8fafc", fontsize=11, pad=10)
        ax.set_ylabel("Volume (M)", color="#cbd5e1", fontsize=9)
        ax.grid(axis="y", linestyle=":", alpha=0.3, color="#64748b")
    elif plot_type == "hist":
        ret = data["returns"] * 100
        n, bins, patches = ax.hist(ret, bins=15, color="#38bdf8", edgecolor="#0f172a", alpha=0.75, density=True)
        mu, std = np.mean(ret), np.std(ret)
        x = np.linspace(ret.min(), ret.max(), 100)
        p = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / std) ** 2)
        ax.plot(x, p, color="#f43f5e", linewidth=2.5, label=f"Normal Fit (μ={mu:.2f}%, σ={std:.2f}%)")
        ax.axvline(mu, color="#22c55e", linestyle="--", label=f"Mean: {mu:.2f}%")
        ax.axvline(np.percentile(ret, 5), color="#eab308", linestyle=":", label="95% VaR Threshold")
        ax.set_title("Market Daily Returns Distribution & Density Estimation", color="#f8fafc", fontsize=11, pad=10)
        ax.set_xlabel("Daily Return (%)", color="#cbd5e1", fontsize=9)
        ax.set_ylabel("Density", color="#cbd5e1", fontsize=9)
        ax.legend(facecolor="#0f172a", edgecolor="#334155", labelcolor="#cbd5e1", fontsize=8)
        ax.grid(True, linestyle=":", alpha=0.3, color="#64748b")
    elif plot_type == "scatter":
        tickers = data["unique_tickers"]
        colors = ["#38bdf8", "#22c55e", "#ec4899", "#f59e0b", "#a855f7", "#06b6d4"]
        for t, col in zip(tickers, colors):
            r = data["ticker_dict"][t]["returns"]
            v = data["ticker_dict"][t]["volatility"]
            ann_ret = np.mean(r) * 252 * 100
            ann_vol = np.mean(v) * 100
            ax.scatter(ann_vol, ann_ret, color=col, s=160, edgecolor="#f8fafc", linewidth=1.5, zorder=5)
            ax.annotate(t, (ann_vol + 0.4, ann_ret), color="#f8fafc", fontsize=9, fontweight="bold")
        ax.set_title("Risk vs. Return Matrix (Annualized Volatility vs Return)", color="#f8fafc", fontsize=11, pad=10)
        ax.set_xlabel("Average Volatility (%)", color="#cbd5e1", fontsize=9)
        ax.set_ylabel("Annualized Expected Return (%)", color="#cbd5e1", fontsize=9)
        ax.grid(True, linestyle=":", alpha=0.3, color="#64748b")
    elif plot_type == "box":
        tickers = data["unique_tickers"]
        spread_data = [data["ticker_dict"][t]["high"] - data["ticker_dict"][t]["low"] for t in tickers]
        box = ax.boxplot(spread_data, tick_labels=tickers, patch_artist=True)
        colors = ["#38bdf8", "#22c55e", "#ec4899", "#f59e0b", "#a855f7", "#06b6d4"]
        for patch, color in zip(box['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
            patch.set_edgecolor("#f8fafc")
        for median in box['medians']:
            median.set_color("#facc15")
            median.set_linewidth(2)
        ax.set_title("Intraday Price Spread Distribution (High - Low) by Stock", color="#f8fafc", fontsize=11, pad=10)
        ax.set_ylabel("Spread (USD)", color="#cbd5e1", fontsize=9)
        ax.grid(axis="y", linestyle=":", alpha=0.3, color="#64748b")
    fig.tight_layout()
    return fig

class StockDashboardGUI:
    def __init__(self, root, data):
        self.root = root
        self.data = data
        self.root.title("P9: Stock Market Dashboard - NumPy Practical Tasks")
        self.root.geometry("1100x720")
        self.root.configure(bg="#0f172a")
        self.setup_ui()
        self.run_all_summary()

    def setup_ui(self):
        header = tk.Frame(self.root, bg="#1e293b", height=50)
        header.pack(fill="x", side="top")
        lbl_title = tk.Label(header, text="STOCK MARKET DASHBOARD | NUMPY ENGINE (P9)", fg="#38bdf8", bg="#1e293b", font=("Segoe UI", 13, "bold"))
        lbl_title.pack(side="left", padx=16, pady=10)
        lbl_sub = tk.Label(header, text="6 Assets | Vectorized Operations | Visualizations", fg="#94a3b8", bg="#1e293b", font=("Segoe UI", 9))
        lbl_sub.pack(side="right", padx=16, pady=10)

        main_pane = tk.Frame(self.root, bg="#0f172a")
        main_pane.pack(fill="both", expand=True, padx=8, pady=8)

        sidebar = tk.Frame(main_pane, bg="#1e293b", width=220)
        sidebar.pack(side="left", fill="y", padx=(0, 8))

        buttons = [
            ("All Tasks Overview", self.run_all_summary),
            ("1. Computation", lambda: self.show_task(task_computation)),
            ("2. Aggregations", lambda: self.show_task(task_aggregations)),
            ("3. Array Broadcasting", lambda: self.show_task(task_computation_arrays)),
            ("4. Comparisons & Masks", lambda: self.show_task(task_comparisons_masks)),
            ("5. Fancy Indexing", lambda: self.show_task(task_fancy_indexing)),
            ("6. Sorting Arrays", lambda: self.show_task(task_sorting_arrays)),
        ]
        tk.Label(sidebar, text="NUMPY TASKS", fg="#64748b", bg="#1e293b", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=12, pady=(12, 4))
        for text, cmd in buttons:
            btn = tk.Button(sidebar, text=text, command=cmd, bg="#334155", fg="#f8fafc", activebackground="#38bdf8", activeforeground="#0f172a", font=("Segoe UI", 9), relief="flat", anchor="w", padx=10, pady=5)
            btn.pack(fill="x", padx=8, pady=2)

        tk.Label(sidebar, text="VISUALIZATIONS", fg="#64748b", bg="#1e293b", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=12, pady=(14, 4))
        plot_btns = [
            ("Line: Prices & SMA", "line"),
            ("Bar: Total Volumes", "bar"),
            ("Histogram: Returns Dist", "hist"),
            ("Scatter: Risk vs Return", "scatter"),
            ("Boxplot: Price Spreads", "box"),
        ]
        for text, ptype in plot_btns:
            btn = tk.Button(sidebar, text=text, command=lambda pt=ptype: self.show_plot(pt), bg="#1e293b", fg="#38bdf8", activebackground="#38bdf8", activeforeground="#0f172a", font=("Segoe UI", 9), relief="groove", anchor="w", padx=10, pady=4)
            btn.pack(fill="x", padx=8, pady=2)

        content_frame = tk.Frame(main_pane, bg="#0f172a")
        content_frame.pack(side="right", fill="both", expand=True)

        self.txt_output = scrolledtext.ScrolledText(content_frame, bg="#0b1120", fg="#38bdf8", insertbackground="#38bdf8", font=("Consolas", 10), height=14, relief="flat", padx=10, pady=10)
        self.txt_output.pack(fill="x", pady=(0, 8))

        self.plot_container = tk.Frame(content_frame, bg="#1e293b")
        self.plot_container.pack(fill="both", expand=True)
        self.fig, self.ax = plt.subplots(figsize=(7, 3.8), facecolor="#0f172a")
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_container)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def show_task(self, task_func):
        res = task_func(self.data)
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, res)

    def show_plot(self, plot_type):
        plot_visualizations(self.data, plot_type=plot_type, ax=self.ax)
        self.canvas.draw()

    def run_all_summary(self):
        chunks = [
            task_computation(self.data),
            task_aggregations(self.data),
            task_computation_arrays(self.data),
            task_comparisons_masks(self.data),
            task_fancy_indexing(self.data),
            task_sorting_arrays(self.data)
        ]
        full_text = "\n\n".join(chunks)
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert(tk.END, full_text)
        self.show_plot("line")

def run_cli(data):
    print("=" * 80)
    print(" STOCK MARKET DASHBOARD: NUMPY OPERATIONS & ANALYSIS (P9) ")
    print("=" * 80)
    print("\n" + task_computation(data))
    print("\n" + task_aggregations(data))
    print("\n" + task_computation_arrays(data))
    print("\n" + task_comparisons_masks(data))
    print("\n" + task_fancy_indexing(data))
    print("\n" + task_sorting_arrays(data))
    print("=" * 80)
    print("Generating visualizations plots in window...")
    for p in ["line", "bar", "hist", "scatter", "box"]:
        fig = plot_visualizations(data, plot_type=p)
        plt.show(block=False)
        plt.pause(0.8)
        plt.close(fig)
    print("CLI Execution Completed Successfully.")

def main():
    data = load_data()
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        run_cli(data)
    else:
        root = tk.Tk()
        app = StockDashboardGUI(root, data)
        root.mainloop()

if __name__ == "__main__":
    main()

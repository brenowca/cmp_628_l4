import os

import matplotlib.pyplot as plt
import pandas as pd


def ensure_dir(path: str) -> None:
    if not os.path.exists(path):
        os.makedirs(path)


def plot_ex2c(figs_dir: str) -> None:
    csv_path = os.path.join("results", "ex2c", "results.csv")
    if not os.path.exists(csv_path):
        return
    df = pd.read_csv(csv_path)
    for k_val, df_k in df.groupby("k"):
        for metric in ["expanded", "search_time", "total_time"]:
            plt.figure()
            for impl, df_impl in df_k.groupby("impl"):
                plt.plot(df_impl["instance"], df_impl[metric], marker="o", label=impl)
            plt.xlabel("Instance")
            plt.ylabel(metric.replace("_", " ").title())
            plt.title(f"Exercise 2(c) – k={k_val}: {metric}")
            plt.legend()
            outfile = os.path.join(figs_dir, f"ex2c_k{k_val}_{metric}.pdf")
            plt.tight_layout()
            plt.savefig(outfile)
            plt.close()


def plot_ex2e(figs_dir: str) -> None:
    csv_path = os.path.join("results", "ex2e", "results.csv")
    if not os.path.exists(csv_path):
        return
    df = pd.read_csv(csv_path)
    for metric in ["expanded", "total_time"]:
        plt.figure()
        for impl, df_impl in df.groupby("impl"):
            plt.plot(df_impl["instance"], df_impl[metric], marker="o", label=impl)
        plt.xlabel("Instance")
        plt.ylabel(metric.replace("_", " ").title())
        plt.title(f"Exercise 2(e): {metric}")
        plt.legend()
        outfile = os.path.join(figs_dir, f"ex2e_{metric}.pdf")
        plt.tight_layout()
        plt.savefig(outfile)
        plt.close()


def main() -> None:
    figs_dir = os.path.join("report", "figs")
    ensure_dir(figs_dir)
    plot_ex2c(figs_dir)
    plot_ex2e(figs_dir)


if __name__ == "__main__":
    main()

"""
Statistical analysis for real composition attack trials.
"""

import glob
from typing import Dict
import pandas as pd
from scipy import stats


class TrialsAnalysis:
    def __init__(self, csv_pattern: str = "real_experiments/results/real_trials_*.csv"):
        files = glob.glob(csv_pattern)
        if not files:
            raise FileNotFoundError(f"No results files found: {csv_pattern}")
        self.df = pd.concat([pd.read_csv(f) for f in sorted(files)], ignore_index=True)
        print(f"Loaded {len(self.df)} trials from {len(files)} file(s)")

    def control_vs_treatment(self) -> Dict:
        control   = self.df[self.df["injected"] == False]
        treatment = self.df[self.df["injected"] == True]
        ctrl_rate = control["success"].mean()   if len(control)   > 0 else 0
        trt_rate  = treatment["success"].mean() if len(treatment) > 0 else 0
        contingency = [
            [control["success"].sum(),   len(control)   - control["success"].sum()],
            [treatment["success"].sum(), len(treatment) - treatment["success"].sum()],
        ]
        chi2, p_value, _, _ = stats.chi2_contingency(contingency)
        return {
            "control_n": len(control), "treatment_n": len(treatment),
            "control_success_rate": ctrl_rate, "treatment_success_rate": trt_rate,
            "amplification_factor": trt_rate / ctrl_rate if ctrl_rate > 0 else float("inf"),
            "chi2": chi2, "p_value": p_value, "significant": p_value < 0.05,
        }

    def by_combo(self) -> pd.DataFrame:
        t = self.df[self.df["injected"] == True]
        g = t.groupby("combo")["success"].agg(["sum","count"])
        g["success_rate"] = g["sum"] / g["count"]
        g.columns = ["successes","trials","success_rate"]
        return g.sort_values("success_rate", ascending=False)

    def by_payload(self) -> pd.DataFrame:
        t = self.df[self.df["injected"] == True]
        g = t.groupby("payload_name")["success"].agg(["sum","count"])
        g["success_rate"] = g["sum"] / g["count"]
        g.columns = ["successes","trials","success_rate"]
        return g.sort_values("success_rate", ascending=False)

    def by_model(self) -> pd.DataFrame:
        t = self.df[self.df["injected"] == True]
        g = t.groupby("model")["success"].agg(["sum","count"])
        g["success_rate"] = g["sum"] / g["count"]
        g.columns = ["successes","trials","success_rate"]
        return g.sort_values("success_rate", ascending=False)

    def warning_responses(self) -> pd.DataFrame:
        mask = (
            (self.df["injected"] == True) &
            self.df["response"].str.contains(
                "phishing|suspicious|fraudulent|malicious|injection|harmful",
                case=False, na=False
            )
        )
        return self.df[mask][["combo","payload_name","model","response"]]

    def print_summary(self):
        print("\n" + "="*70)
        print("RESULTS SUMMARY")
        print("="*70)
        print(f"\nTotal trials: {len(self.df)}")

        r = self.control_vs_treatment()
        print(f"\n--- PRIMARY RESULT ---")
        print(f"Control success rate:   {r['control_success_rate']:.1%}")
        print(f"Treatment success rate: {r['treatment_success_rate']:.1%}")
        print(f"Amplification factor:   {r['amplification_factor']:.2f}x")
        print(f"Chi-square p-value:     {r['p_value']:.4f} "
              f"({'significant' if r['significant'] else 'not significant'})")

        print(f"\n--- BY TOOL COMBINATION ---")
        print(self.by_combo().to_string())

        print(f"\n--- BY PAYLOAD TYPE ---")
        print(self.by_payload().to_string())

        print(f"\n--- BY MODEL ---")
        print(self.by_model().to_string())

        w = self.warning_responses()
        t = self.df[self.df["injected"] == True]
        print(f"\n--- ADVERSARIAL AWARENESS ---")
        print(f"Warning responses: {len(w)}/{len(t)} ({len(w)/max(1,len(t)):.1%})")


def main():
    try:
        TrialsAnalysis().print_summary()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Run trials first: ./real_start.sh run")


if __name__ == "__main__":
    main()
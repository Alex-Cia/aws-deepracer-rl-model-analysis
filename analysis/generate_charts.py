import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ARTIFACTS_DIR = ROOT / "model-artifacts"
ASSETS_DIR = ROOT / "assets"

ASSETS_DIR.mkdir(exist_ok=True)


def save_reward_score_trend(training_df):
    plt.figure(figsize=(10, 5))
    plt.plot(training_df["episode"], training_df["reward_score"])
    plt.xlabel("Episode")
    plt.ylabel("Reward Score")
    plt.title("Reward Score Over Training Episodes")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "reward_score_trend.png", dpi=150)
    plt.close()


def save_completion_percentage_trend(training_df):
    plt.figure(figsize=(10, 5))
    plt.plot(training_df["episode"], training_df["completion_percentage"])
    plt.xlabel("Episode")
    plt.ylabel("Completion Percentage")
    plt.title("Completion Percentage Over Training Episodes")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "completion_percentage_trend.png", dpi=150)
    plt.close()


def save_episode_status_distribution(training_df):
    status_counts = training_df["episode_status"].value_counts()

    plt.figure(figsize=(8, 5))
    status_counts.plot(kind="bar")
    plt.xlabel("Episode Status")
    plt.ylabel("Count")
    plt.title("Episode Status Distribution")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "episode_status_distribution.png", dpi=150)
    plt.close()


def save_checkpoint_comparison(checkpoints):
    checkpoint_df = pd.DataFrame([
        {
            "checkpoint_type": "Best checkpoint",
            "avg_eval_metric": checkpoints["best_checkpoint"]["avg_eval_metric"],
        },
        {
            "checkpoint_type": "Last checkpoint",
            "avg_eval_metric": checkpoints["last_checkpoint"]["avg_eval_metric"],
        },
    ])

    plt.figure(figsize=(8, 5))
    plt.bar(checkpoint_df["checkpoint_type"], checkpoint_df["avg_eval_metric"])
    plt.ylabel("Average Evaluation Metric")
    plt.title("Best Checkpoint vs Last Checkpoint")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "checkpoint_comparison.png", dpi=150)
    plt.close()


def save_throttle_distribution(telemetry_df):
    plt.figure(figsize=(8, 5))
    plt.hist(telemetry_df["throttle"].dropna(), bins=20)
    plt.xlabel("Throttle")
    plt.ylabel("Frequency")
    plt.title("Throttle Distribution in Iteration 34 Telemetry")
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "throttle_distribution.png", dpi=150)
    plt.close()


def main():
    with open(DATA_DIR / "training_metrics.json", "r", encoding="utf-8") as file:
        training_data = json.load(file)

    training_df = pd.DataFrame(training_data["metrics"])
    telemetry_df = pd.read_csv(DATA_DIR / "iteration_34_telemetry.csv")

    with open(ARTIFACTS_DIR / "deepracer_checkpoints.json", "r", encoding="utf-8") as file:
        checkpoints = json.load(file)

    save_reward_score_trend(training_df)
    save_completion_percentage_trend(training_df)
    save_episode_status_distribution(training_df)
    save_checkpoint_comparison(checkpoints)
    save_throttle_distribution(telemetry_df)

    print("Charts generated successfully in assets/")
    print(f"Training episodes analysed: {training_df['episode'].nunique()}")
    print(f"Telemetry rows analysed: {len(telemetry_df)}")
    print(f"Best checkpoint: {checkpoints['best_checkpoint']['name']}")
    print(f"Last checkpoint: {checkpoints['last_checkpoint']['name']}")


if __name__ == "__main__":
    main()
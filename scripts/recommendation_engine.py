import pandas as pd


def generate_recommendations(file_path):
    df = pd.read_csv(file_path)

    recommendations = []

    for _, resource in df.iterrows():

        cpu = resource["cpu_avg_percent"]
        memory = resource["memory_avg_percent"]
        days_unused = resource["last_used_days_ago"]
        cost = resource["estimated_monthly_cost_usd"]

        if cpu < 5 and memory < 15 and days_unused >= 7:
            action = "Review for shutdown"
            reason = "Very low CPU and memory usage; unused for at least 7 days."

        elif cpu < 20 and memory < 30:
            action = "Review for downsizing"
            reason = "Low resource utilization suggests a smaller instance may be sufficient."

        else:
            action = "No optimization suggested"
            reason = "Resource utilization does not meet the optimization thresholds."

        recommendations.append({
            "resource_id": resource["resource_id"],
            "recommended_action": action,
            "reason": reason,
            "estimated_monthly_cost_usd": cost,
            "potential_monthly_savings_usd": cost if action == "Review for shutdown" else 0
        })

    return pd.DataFrame(recommendations)


if __name__ == "__main__":
    result = generate_recommendations("data/cleaned_resources.csv")
    print(result.to_string(index=False))
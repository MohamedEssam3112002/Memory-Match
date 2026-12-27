def leaderboard(results, difficulty):
    """Filter and rank game results by difficulty."""

    # Select only results from the requested difficulty.
    filtered_result = [
        result for result in results
        if result['Difficulty'] == difficulty
    ]

    # Rank by highest score, shortest time, then fewest attempts.
    filtered_result.sort(
        key=lambda x: (-x['Score'], x['Elapsed Time'], x['Attempts'])
    )

    return filtered_result
def calculate_health(stats):

    score = 100

    score -= stats["classes"] * 2
    score -= stats["functions"] // 10

    if score < 0:
        score = 0

    return score
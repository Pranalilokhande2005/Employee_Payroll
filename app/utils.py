def calculate_tax(total_income: float) -> float:
    if total_income <= 250000:
        return 0
    elif total_income <= 500000:
        return (total_income - 250000) * 0.05
    elif total_income <= 1000000:
        return (250000 * 0.05) + (total_income - 500000) * 0.20
    else:
        return (250000 * 0.05) + (500000 * 0.20) + (total_income - 1000000) * 0.30

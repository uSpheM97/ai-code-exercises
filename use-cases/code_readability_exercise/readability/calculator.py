def calculate_compound_interest(principal, rate, time, additional=0, frequency=12):
    """
    Calculate compound interest with optional periodic contributions.

    Parameters:
        principal (float): Initial amount of money invested.
        rate (float): Annual interest rate (percentage).
        time (int): Investment duration in years.
        additional (float, optional): Additional contribution made annually. Default is 0.
        frequency (int, optional): Number of compounding periods per year. Default is 12.

    Returns:
        dict: A dictionary containing:
            - final_amount (float): Total value after interest and contributions.
            - interest_earned (float): Total interest earned.
            - total_contributions (float): Total money invested.
    """
    result = principal
    rate_per_period = rate / 100 / frequency
    total_periods = time * frequency

    for period in range(1, total_periods + 1):
        interest = result * rate_per_period
        result += interest

        # Add annual contribution (once per year, not after last period)
        if period % frequency == 0 and period < total_periods:
            result += additional

    total_contributions = principal + (additional * (time - 1))

    return {
        "final_amount": round(result, 2),
        "interest_earned": round(result - total_contributions, 2),
        "total_contributions": total_contributions
    }
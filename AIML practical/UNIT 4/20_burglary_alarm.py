def burglary_alarm_network() -> dict:
    burglary = 0.001
    earthquake = 0.002
    alarm_given_b_and_e = 0.95
    alarm_given_b_and_not_e = 0.94
    alarm_given_not_b_and_e = 0.29
    alarm_given_not_b_and_not_e = 0.001
    p_alarm = (
        burglary * earthquake * alarm_given_b_and_e
        + burglary * (1 - earthquake) * alarm_given_b_and_not_e
        + (1 - burglary) * earthquake * alarm_given_not_b_and_e
        + (1 - burglary) * (1 - earthquake) * alarm_given_not_b_and_not_e
    )
    joint = burglary * (earthquake * alarm_given_b_and_e
                         + (1 - earthquake) * alarm_given_b_and_not_e)
    return {
        "P(B and A)": joint,
        "P(B | A)": joint / p_alarm,
        "P(B)": burglary,
        "P(E)": earthquake,
        "P(A)": p_alarm,
    }


if __name__ == "__main__":
    print(burglary_alarm_network())

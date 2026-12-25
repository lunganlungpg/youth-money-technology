"""Loans, monthly saving and the average result of a gamble."""


def emi(loan, yearly_rate, months):
    """Equal monthly payment (EMI) of a loan. The rate is nominal, charged monthly."""
    if loan < 0 or months <= 0 or yearly_rate < 0:
        raise ValueError("need loan >= 0, months > 0 and yearly_rate >= 0")
    r = yearly_rate / 12
    return loan / months if r == 0 else loan * r / (1 - (1 + r) ** -months)


def max_loan(monthly_payment, yearly_rate, months):
    """Largest loan that a monthly payment can repay."""
    return monthly_payment / emi(1.0, yearly_rate, months)


def sip_value(monthly, yearly_return, months):
    """Value of equal savings at the start of each month, at a constant effective return."""
    if months < 0 or yearly_return <= -1:
        raise ValueError("need months >= 0 and yearly_return > -1")
    g = (1 + yearly_return) ** (1 / 12)
    if abs(g - 1) < 1e-12:
        return float(monthly * months)
    return monthly * g * (g**months - 1) / (g - 1)


def expected_result(share_losing, average_gain, average_loss):
    """Average result for everyone, from the average gain of winners and loss of losers."""
    if not 0 <= share_losing <= 1:
        raise ValueError("share_losing must be between 0 and 1")
    return (1 - share_losing) * average_gain - share_losing * average_loss

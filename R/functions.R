# The same functions as the Python package, in base R.

emi <- function(loan, yearly_rate, months) {
  r <- yearly_rate / 12
  if (r == 0) loan / months else loan * r / (1 - (1 + r)^-months)
}

max_loan <- function(monthly_payment, yearly_rate, months) {
  monthly_payment / emi(1, yearly_rate, months)
}

sip_value <- function(monthly, yearly_return, months) {
  g <- (1 + yearly_return)^(1 / 12)
  if (abs(g - 1) < 1e-12) return(monthly * months)
  monthly * g * (g^months - 1) / (g - 1)
}

# Average result for everyone, from the average gain of winners and loss of losers
expected_result <- function(share_losing, average_gain, average_loss) {
  (1 - share_losing) * average_gain - share_losing * average_loss
}

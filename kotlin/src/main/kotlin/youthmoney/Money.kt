package youthmoney

import kotlin.math.abs
import kotlin.math.pow

/** Equal monthly payment of a loan. */
fun emi(loan: Double, yearlyRate: Double, months: Double): Double {
    require(loan >= 0 && yearlyRate >= 0 && months > 0)
    val r = yearlyRate / 12
    return if (r == 0.0) loan / months else loan * r / (1 - (1 + r).pow(-months))
}

fun maxLoan(monthlyPayment: Double, yearlyRate: Double, months: Double): Double =
    monthlyPayment / emi(1.0, yearlyRate, months)

/** Value of equal savings at the start of each month, at a constant effective yearly return. */
fun sipValue(monthly: Double, yearlyReturn: Double, months: Double): Double {
    require(yearlyReturn > -1 && months >= 0)
    val g = (1 + yearlyReturn).pow(1.0 / 12)
    return if (abs(g - 1) < 1e-12) monthly * months else monthly * g * (g.pow(months) - 1) / (g - 1)
}

/** Average result for everyone, from the average gain of winners and loss of losers. */
fun expectedResult(shareLosing: Double, averageGain: Double, averageLoss: Double): Double {
    require(shareLosing in 0.0..1.0)
    return (1 - shareLosing) * averageGain - shareLosing * averageLoss
}

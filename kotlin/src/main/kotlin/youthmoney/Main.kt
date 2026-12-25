package youthmoney

/** One example of every function. */
fun main() {
    println("emi: ${emi(5000000.0, 0.0925, 240.0)}")
    println("max loan: ${maxLoan(40000.0, 0.0925, 240.0)}")
    println("sip value: ${sipValue(5000.0, 0.1, 240.0)}")
    println("expected result: ${expectedResult(0.877, 1.22, 1.47)}")
}

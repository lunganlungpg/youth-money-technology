package youthmoney

import java.io.File
import kotlin.math.abs
import kotlin.math.max
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue

class FunctionsTest {
    private val functions: Map<String, (List<Double>) -> Double> = mapOf(
        "emi" to { a -> emi(a[0], a[1], a[2]) },
        "max_loan" to { a -> maxLoan(a[0], a[1], a[2]) },
        "sip_value" to { a -> sipValue(a[0], a[1], a[2]) },
        "expected_result" to { a -> expectedResult(a[0], a[1], a[2]) },
    )

    @Test
    fun `same values as the Python version`() {
        val rows = File("../results/reference.csv").readLines().drop(1).map { it.split(",") }
        assertEquals(functions.keys, rows.map { it[0] }.toSet())
        for ((name, arguments, value) in rows) {
            val want = value.toDouble()
            val got = functions.getValue(name)(arguments.split(" ").map(String::toDouble))
            assertTrue(abs(got - want) <= 1e-9 * max(1.0, abs(want)), "$name($arguments): $got, not $want")
        }
    }

    @Test
    fun `impossible input is refused`() {
        assertFailsWith<IllegalArgumentException> { emi(1.0, 0.1, 0.0) }
    }
}

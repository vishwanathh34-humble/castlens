import java.io.File

// Coordinates have already been reduced to abstract sectors by the local adapter.
private val sectors = "ABC".flatMap { x -> (1..3).map { y -> "$x$y" } }.sortedBy { it.last() }
private data class Round(val values: List<String>) {
    val events = values[9].split(",").filterNot { it == "-" }
    val group = listOf(4,2,5,6,7,0,3).map { values[it] }
    val number = values[8].toInt()
    init {
        require(values.size == 12 && number > 0 && values[10].toInt() >= 0)
        require(events.size == values[11].toInt() && events.all { it.matches(Regex("[PL][ABC][123]")) })
    }
}
fun main(args: Array<String>) {
    val groups = File(args.single()).readLines().map { Round(it.split('\t')) }.groupBy { it.group }
    for ((key, rounds) in groups) {
        require(rounds.distinctBy { it.number }.size == rounds.size) { "Repeated round key" }
        for (phase in listOf("P","L","*")) {
            val filtered = rounds.map { r -> r.events.filter { phase=="*" || it.startsWith(phase) }.map { it.drop(1) } }
            val counts = sectors.map { sector -> filtered.count { sector in it } }
            val markers = sectors.map { cell ->
                fun first(test: (List<String>)->Boolean) = filtered.indexOfFirst(test).let { if (it<0) 0 else rounds[it].number }
                val yes = first { cell in it }
                val other = first { it.isNotEmpty() && cell !in it }
                val no = if (other>0) other else first { cell !in it }
                "$yes/$no"
            }
            val perSector = sectors.map { cell -> filtered.sumOf { row -> row.count { it==cell } } }
            val totalEvents = filtered.sumOf { it.size }
            val located = filtered.count { it.isNotEmpty() }
            val missing = rounds.sumOf { it.values[10].toInt() }
            println((key+listOf(phase,rounds.size,totalEvents,located,missing,counts.joinToString(","),markers.joinToString(","),perSector.joinToString(","))).joinToString("\t"))
        }
    }
}

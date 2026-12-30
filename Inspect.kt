import com.intellij.openapi.util.Disposer
import com.intellij.psi.PsiErrorElement
import com.intellij.psi.util.PsiTreeUtil
import org.jetbrains.kotlin.cli.jvm.compiler.EnvironmentConfigFiles
import org.jetbrains.kotlin.cli.jvm.compiler.KotlinCoreEnvironment
import org.jetbrains.kotlin.config.CompilerConfiguration
import org.jetbrains.kotlin.psi.KtPsiFactory
import org.jetbrains.kotlin.psi.KtNamedFunction
import org.jetbrains.kotlin.psi.KtCallExpression
import org.jetbrains.kotlin.psi.KtBinaryExpression
import java.io.File

// Syntax-level audit for a retired selector. A passing scan still needs behavioral tests.
fun main(args:Array<String>){
    val owner=Disposer.newDisposable()
    try {
        val env=KotlinCoreEnvironment.createForProduction(owner,CompilerConfiguration(),EnvironmentConfigFiles.JVM_CONFIG_FILES)
        val src=KtPsiFactory(env.project,false).createFile("Summarize.kt",File(args.single()).readText())
        require(PsiTreeUtil.findChildrenOfType(src,PsiErrorElement::class.java).isEmpty())
        val calls=PsiTreeUtil.findChildrenOfType(src,KtCallExpression::class.java)
        val early= calls.filter { c ->
            c.calleeExpression?.text in setOf("first","firstOrNull") &&
                PsiTreeUtil.findChildrenOfType(c,KtBinaryExpression::class.java).any {
                    it.operationReference.text=="!in"
                } && !c.text.contains("isNotEmpty")
        }
        println("IntelliJ PSI | Kotlin syntax OK | risky negative-only selection calls = "+early.size)
        check(early.isEmpty()){"A negative-only selection can return an empty round"}
    } finally { Disposer.dispose(owner) }
}

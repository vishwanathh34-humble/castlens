import com.intellij.util.diff.Diff;
import java.nio.file.*;
import java.util.*;

// Use IntelliJ IDEA's own diff engine. Do not print any proprietary rows on failure.
public class Compare {
    public static void main(String[] args) throws Exception {
        String[] expected = Files.readAllLines(Path.of(args[0])).stream().sorted().toArray(String[]::new);
        String[] actual = Files.readAllLines(Path.of(args[1])).stream().sorted().toArray(String[]::new);
        Diff.Change difference = Diff.buildChanges(expected, actual);
        if(difference != null) {
            System.err.println("FAIL first differing row "+(difference.line0+1));
            System.exit(1);
        }
        if(actual.length==0) throw new IllegalArgumentException("Empty comparison");
        System.out.println("PASS IntelliJ Diff | "+actual.length+" rows | no differences");
    }
}

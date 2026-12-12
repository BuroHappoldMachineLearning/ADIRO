// Validate many data graphs with Apache Jena's SHACL validator in one JVM (#421).
//
// scripts/validate_data.py runs Jena's own command, `shacl validate`, once per run. The tests compare Jena with pyshacl on
// hundreds of graphs, and a JVM start per graph would cost 1-2 s each, so they run this file instead, through Java's source
// launcher (a JDK, Java 17 or later), with Jena's lib/ on the class path:
//
//     java -cp "<jena>/lib/*" scripts/jena/ShaclBatch.java BATCH.tsv
//
// Each line of BATCH.tsv is `shapes<TAB>data<TAB>report`: the shapes file, the data file and the file the report is written
// to, as Turtle. Each graph is validated exactly as `shacl validate --shapes S --data D` does (shacl/shacl_validate.java in
// jena-cmds): the files are loaded with RDFDataMgr, the shapes with their owl:imports, and the report is the validator's
// full report graph. A shapes file named on several lines is parsed once.
//
// Part of the repository's code (GPL-3.0). Jena itself (Apache-2.0) is downloaded at run time and is not part of the
// repository or of the released checks.

import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.apache.jena.graph.Graph;
import org.apache.jena.riot.Lang;
import org.apache.jena.riot.RDFDataMgr;
import org.apache.jena.shacl.Imports;
import org.apache.jena.shacl.ShaclValidator;
import org.apache.jena.shacl.Shapes;
import org.apache.jena.shacl.ValidationReport;
import org.apache.jena.sys.JenaSystem;

public class ShaclBatch {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) {
            System.err.println("usage: ShaclBatch BATCH.tsv (shapes<TAB>data<TAB>report per line)");
            System.exit(2);
        }
        JenaSystem.init();
        List<String> lines = Files.readAllLines(Path.of(args[0]), StandardCharsets.UTF_8);
        Map<String, Shapes> parsed = new HashMap<>();
        for (String line : lines) {
            if (line.isBlank())
                continue;
            String[] fields = line.split("\t");
            if (fields.length != 3)
                throw new IllegalArgumentException("not shapes<TAB>data<TAB>report: " + line);
            String shapesFile = fields[0], dataFile = fields[1], reportFile = fields[2];
            Shapes shapes = parsed.computeIfAbsent(shapesFile, file -> {
                Graph shapesGraph = Imports.withImports(file, RDFDataMgr.loadGraph(file));
                return ShaclValidator.get().parse(shapesGraph);
            });
            Graph data = RDFDataMgr.loadGraph(dataFile);
            ValidationReport report = ShaclValidator.get().validate(shapes, data);
            try (OutputStream out = Files.newOutputStream(Path.of(reportFile))) {
                RDFDataMgr.write(out, report.getGraph(), Lang.TTL);
            }
        }
    }
}

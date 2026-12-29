"""Regression tests for compare-configuration-metadata.py (stdlib only)."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/spring-boot-migration/scripts/compare-configuration-metadata.py"
METADATA = "META-INF/spring-configuration-metadata.json"


def make_jar(path, properties):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as jar:
        jar.writestr(METADATA, json.dumps({"properties": properties}))


class MetadataComparisonTests(unittest.TestCase):
    def test_cli_compares_property_and_source_types_and_preserves_duplicates(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_a = root / "source" / "spring-a-3.5.16.jar"
            source_b = root / "source" / "custom-b-1.0.0.jar"
            target_a = root / "target" / "spring-a-4.2.1.jar"
            make_jar(source_a, [
                {"name": "demo.unchanged", "type": "java.lang.String", "sourceType": "demo.Settings"},
                {"name": "demo.changed", "type": "java.lang.Integer", "sourceType": "demo.OldSettings", "defaultValue": 1},
                {"name": "demo.duplicate", "type": "java.lang.String", "sourceType": "demo.Settings"},
            ])
            make_jar(source_b, [
                {"name": "demo.duplicate", "type": "java.lang.String", "sourceType": "demo.Settings"}
            ])
            make_jar(target_a, [
                {"name": "demo.unchanged", "type": "java.lang.String", "sourceType": "demo.Settings"},
                {"name": "demo.changed", "type": "java.lang.Long", "sourceType": "demo.NewSettings", "defaultValue": 2},
                {"name": "demo.added", "type": "java.lang.Boolean"},
            ])
            source_cp = root / "source-classpath.txt"
            target_cp = root / "target-classpath.txt"
            source_cp.write_text(f"{source_a}\n{source_b}\n", encoding="utf-8")
            target_cp.write_text(str(target_a), encoding="utf-8")
            output = root / "reports" / "comparison.csv"
            run = subprocess.run(
                [sys.executable, str(SCRIPT), "--source-classpath", str(source_cp),
                 "--target-classpath", str(target_cp), "--output", str(output)],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            with output.open(encoding="utf-8-sig", newline="") as handle:
                rows = {row["property"]: row for row in csv.DictReader(handle)}

            self.assertEqual(rows["demo.unchanged"]["status"], "UNCHANGED")
            self.assertEqual(
                rows["demo.changed"]["status"],
                "SOURCE_TYPE_CHANGED+TYPE_CHANGED+DEFAULT_CHANGED",
            )
            self.assertEqual(rows["demo.changed"]["source_property_type"], "java.lang.Integer")
            self.assertEqual(rows["demo.changed"]["source_source_type"], "demo.OldSettings")
            self.assertEqual(rows["demo.changed"]["target_property_type"], "java.lang.Long")
            self.assertEqual(rows["demo.changed"]["target_source_type"], "demo.NewSettings")
            self.assertEqual(rows["demo.added"]["status"], "ADDED")
            self.assertIn("spring-a || custom-b", rows["demo.duplicate"]["source_artifact"])
            self.assertIn("2 JAR(s)", run.stderr)  # missing metadata is reported, not hidden

    def test_empty_classpath_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_cp, target_cp = root / "source.txt", root / "target.txt"
            source_cp.write_text("", encoding="utf-8")
            target_cp.write_text("placeholder.jar", encoding="utf-8")
            run = subprocess.run(
                [sys.executable, str(SCRIPT), "--source-classpath", str(source_cp),
                 "--target-classpath", str(target_cp), "--output", str(root / "out.csv")],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(run.returncode, 2)
            self.assertIn("both classpath files must contain", run.stderr)


if __name__ == "__main__":
    unittest.main()

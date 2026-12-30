import csv
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import check_structure as check


class StructureTests(unittest.TestCase):
    def test_reference_model(self):
        with redirect_stdout(StringIO()):
            check.main()
        parts, assemblies = check.expand(check.read_step())
        self.assertEqual((len(parts), sum(parts.values())), (69, 715))
        self.assertEqual((len(assemblies), sum(assemblies.values())), (8, 17))
        self.assertEqual(parts["Part", "Combustion_chamber"], 6)
        self.assertEqual(assemblies["Assembly", "Combustion_chamber"], 6)

    def test_changed_quantity(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "data"
            shutil.copytree(check.DATA, path)
            with patch.object(check, "DATA", path):
                rows = list(check.rows("step.csv"))
                rows[0]["quantity_per_parent"] = str(int(rows[0]["quantity_per_parent"]) + 1)
                with (path / "step.csv").open("w", newline="", encoding="utf-8") as out:
                    writer = csv.DictWriter(out, fieldnames=rows[0].keys())
                    writer.writeheader()
                    writer.writerows(rows)
                with self.assertRaisesRegex(ValueError, "quantities differ"):
                    check.main()

    def test_cycle(self):
        with self.assertRaisesRegex(ValueError, "Cycle"):
            check.expand({check.ROOT: {check.ROOT: 1}})


if __name__ == "__main__":
    unittest.main()

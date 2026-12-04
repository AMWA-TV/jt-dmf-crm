import copy
import unittest
from pathlib import Path

import yaml

from validate_manifest import ManifestValidator, make_strict


class ManifestValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).parent
        cls.schema = yaml.safe_load(
            (root / "schema" / "resource_manifest_schema.yaml").read_text()
        )
        cls.manifest = yaml.safe_load(
            (root / "resource_manifest_mixed.yaml").read_text()
        )

    def test_numeric_range_order_in_both_profiles(self):
        for strict in (False, True):
            schema = make_strict(self.schema) if strict else self.schema
            validator = ManifestValidator(schema)
            for minimum, maximum, valid in (
                (1, 2, True),
                (2, 2, True),
                (2, 1, False),
                ("2GB", "1GB", True),
                (2, "1GB", True),
            ):
                with self.subTest(strict=strict, minimum=minimum, maximum=maximum):
                    manifest = copy.deepcopy(self.manifest)
                    manifest["spec"]["requirements"]["host_capabilities"]["gpu"][0][
                        "compute_units"
                    ] = {"min": minimum, "max": maximum}
                    self.assertEqual(validator.is_valid(manifest), valid)

    def test_strict_extensions_and_unknown_fields(self):
        strict = ManifestValidator(make_strict(self.schema))
        manifest = copy.deepcopy(self.manifest)
        requirements = manifest["spec"]["requirements"]
        requirements["x-custom"] = {}
        self.assertTrue(strict.is_valid(manifest))
        requirements["memroy"] = {}
        self.assertFalse(strict.is_valid(manifest))
        self.assertTrue(ManifestValidator(self.schema).is_valid(manifest))

    def test_throughput_units_are_not_restricted(self):
        manifest = copy.deepcopy(self.manifest)
        manifest["spec"]["requirements"]["memory"][0]["throughput"] = {
            "total": "3GB/s"
        }
        self.assertTrue(ManifestValidator(self.schema).is_valid(manifest))
        self.assertTrue(ManifestValidator(make_strict(self.schema)).is_valid(manifest))

    def test_sink_claim_matches_manifest_throughput(self):
        demo = Path(__file__).parent.parent / "examples" / "riedel-mxl-sink-demo"
        manifest = yaml.safe_load(
            (demo / "manifest" / "resource_manifest_mxl_sink.yaml").read_text()
        )
        claim = next(yaml.safe_load_all(
            (demo / "kubernetes" / "kubernetes_mxl_sink.yaml").read_text()
        ))
        throughput = manifest["spec"]["requirements"]["memory"][0]["throughput"]["total"]
        quantity = claim["spec"]["spec"]["devices"]["requests"][0]["exactly"][
            "capacity"
        ]["requests"]["mem"]
        self.assertEqual(throughput, f"{quantity}/s")


if __name__ == "__main__":
    unittest.main()

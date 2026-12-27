import unittest
from pathlib import Path

from scripts.profile import ROOT, check_assets, render

SOURCE = (ROOT / "PROFILE_CONTENT.md").read_text(encoding="utf-8")


class Profile(unittest.TestCase):
    def test_readme_is_current(self):
        self.assertEqual(
            render(SOURCE), (ROOT / "README.md").read_text(encoding="utf-8")
        )

    def test_project_text_and_tools_survive(self):
        profile = render(SOURCE)
        section = SOURCE.split("## Projects\n\n", 1)[1].split(
            "\n\n## Try the tools", 1
        )[0]
        self.assertIn(section, profile)
        self.assertIn("RecordingCheck.html", profile)
        self.assertIn("robosyn-motion#try-the-comparison", profile)

    def test_honors_link_lands_on_the_full_version(self):
        self.assertIn("PROFILE_CONTENT.md#education-and-honors", render(SOURCE))
        self.assertIn("## Education and honors\n", SOURCE)

    def test_asset_references(self):
        profile = render(SOURCE)
        check_assets(profile)
        with self.assertRaisesRegex(ValueError, "Missing artwork"):
            check_assets(profile, Path(__file__).parent)

    def test_a_duplicate_heading_is_not_silently_discarded(self):
        with self.assertRaises(ValueError):
            render(SOURCE + "\n## Projects\n")

    def test_an_incomplete_link_is_reported(self):
        with self.assertRaisesRegex(ValueError, "full HTTPS"):
            render(SOURCE + "\n[Project](example.org)\n")

import unittest
from pathlib import Path

from scripts.profile import ROOT, check_assets, render

SOURCE = (ROOT / "PROFILE_CONTENT.md").read_text(encoding="utf-8")


class Profile(unittest.TestCase):
    def test_readme_is_current(self):
        self.assertEqual(
            render(SOURCE), (ROOT / "README.md").read_text(encoding="utf-8")
        )

    def test_research_experience_and_projects_keep_their_content_and_order(self):
        profile = render(SOURCE)
        _, rest = SOURCE.split("## Research and internship experience\n\n", 1)
        history, rest = rest.split("\n\n## Projects\n\n", 1)
        projects = rest.split("\n\n## Education and honors", 1)[0]
        self.assertLess(profile.index(history), profile.index(projects))
        for title in ("SLA-TriMix", "RoboSyn Challenge", "TwinPath Wrist", "LeHome Challenge"):
            self.assertIn("### " + title, profile)
        self.assertIn("https://github.com/YifanLiu-AI/slai-manipulation)", profile)
        self.assertIn("https://github.com/YifanLiu-AI/lehome-challenge)", profile)

    def test_contact_and_full_research_link_survive(self):
        profile = render(SOURCE)
        self.assertIn("[Research details](", profile)
        self.assertIn("[Email](mailto:", profile)
        with self.assertRaisesRegex(ValueError, "link to the GitHub profile"):
            render(SOURCE.replace("[GitHub profile]", "[Changed]"))

    def test_honors_link_lands_on_the_full_version(self):
        self.assertIn("PROFILE_CONTENT.md#education-and-honors", render(SOURCE))
        self.assertIn("## Education and honors\n", SOURCE)

    def test_asset_references(self):
        profile = render(SOURCE)
        check_assets(profile)
        with self.assertRaisesRegex(ValueError, "Missing profile source"):
            check_assets(profile, Path(__file__).parent)
        with self.assertRaisesRegex(ValueError, "Missing artwork"):
            check_assets('<img src="assets/missing.png">', Path(__file__).parent)

    def test_the_profile_works_without_images(self):
        profile = render(SOURCE)
        headings = [line for line in profile.splitlines() if line.startswith(("# ", "## "))]
        self.assertEqual(headings, ["# Yifan Liu", "## About", "## Experience", "## Projects"])
        self.assertNotIn("<img", profile)
        self.assertNotIn(".svg", profile)
        self.assertNotIn("![", profile)
        self.assertIn("robot manipulation", profile)
        self.assertIn("The Hong Kong Polytechnic University", profile)

    def test_a_duplicate_heading_is_not_silently_discarded(self):
        with self.assertRaises(ValueError):
            render(SOURCE + "\n## Projects\n")

    def test_an_incomplete_link_is_reported(self):
        with self.assertRaisesRegex(ValueError, "full HTTPS"):
            render(SOURCE + "\n[Project](example.org)\n")

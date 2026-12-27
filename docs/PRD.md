# A research profile a reader can explore

[![Profile checks](https://github.com/YifanLiu-AI/YifanLiu-AI/actions/workflows/profile.yml/badge.svg)](https://github.com/YifanLiu-AI/YifanLiu-AI/actions/workflows/profile.yml)

A reader arriving from a paper should be able to tell what Yifan worked on, where each result came from and how to try the tools. A prospective collaborator should be able to find contact details and the full education record even when images are unavailable.

## Reading paths

- [The profile](../README.md) leads with research interests and projects. The paper, code, competition results and archived work stay next to their respective descriptions.
- The recording viewer and collection log example offer two small experiments. The inputs are synthetic. The real-robot competition outcome and training-scenario results stay with their own projects.
- [The text version](../PROFILE_CONTENT.md) includes projects, affiliations, education and honors in plain Markdown.

## Editing

Edit `PROFILE_CONTENT.md`. Keep the team, dates, authorship, publication status, task and evaluation setting attached to the relevant result. Keep contact details in the opening paragraph. Use full HTTPS links so the text still works outside the repository.

Run these commands at the repository root with Python 3.10 or later. No dependencies are required.

```sh
python3 scripts/profile.py
python3 scripts/profile.py --check
python3 -m unittest discover -s tests
```

The first command writes the profile README. The second checks that the two versions agree and the artwork is present. Tests cover the project text, navigation and missing assets. Before changing a publication status or a score, check it against the original source. Review external links in a browser when their destinations change.


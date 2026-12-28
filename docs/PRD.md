# Maintaining Yifan’s research profile

[![Profile checks](https://github.com/YifanLiu-AI/YifanLiu-AI/actions/workflows/profile.yml/badge.svg)](https://github.com/YifanLiu-AI/YifanLiu-AI/actions/workflows/profile.yml)

The [profile](../README.md) introduces Yifan’s work in robot manipulation. Readers can follow a project to its report, code, checkpoints or competition archive. A prospective collaborator can see the labs, mentors and collaborators involved, then use the email link at the top.

## Update the profile

Edit [PROFILE_CONTENT.md](../PROFILE_CONTENT.md). It doubles as a text version of the profile, including the education and honors list. Keep the experience section before the projects, and give each project a short account of the research question or result and Yifan’s contribution.

When updating a result, include its evaluation setting. The real-robot finals, simulation rankings and success rates on training scenarios measure different things. Keep a paper under review labeled as such until the authors confirm a decision.

## Preview and check

Run these commands from the repository root with Python 3.10 or later. The renderer uses the standard library.

```sh
python3 scripts/profile.py
python3 scripts/profile.py --check
python3 -m unittest discover -s tests
```

The first command regenerates the README using the local banner and section artwork. The check compares the rendered text and verifies that the files exist. The tests cover section order, names, research links and navigation between the two views. Review changes to external links and publication details against the relevant sources before publishing.

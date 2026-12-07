# code-submissions

# Code & Repository Submission Guidelines for Authors

Welcome to the official code and reproducibility hub for the **Journal of Global Institute for Optimization** (published by the [Global Institute for Optimization](https://www.optimization-institute.com/)).

To promote reproducible science and open-source adoption, we link published articles directly to authors' external GitHub repositories. **You retain full ownership, control, and maintenance of your codebase**—the Institute does not fork, copy, or host your repository.

---

## Submission Workflow Overview

1. **Prepare** your public GitHub repository with an open-source license, documentation, and sample data.
2. **Archive** a permanent, citable snapshot of your release via Zenodo.
3. **Add** a `CITATION.cff` file to your repository root.
4. **Submit** both your live GitHub URL and Zenodo DOI with your manuscript.

---

## Step 1: Prepare Your Public GitHub Repository

Before submitting your manuscript, verify that your repository is set to **Public** and includes:

* **An Open-Source License (`LICENSE`):** Include an Open Source Initiative (OSI)-approved license file (such as MIT, Apache 2.0, BSD-3-Clause, or GNU AGPL-3.0) in the root directory.
* **Clear Documentation (`README.md`):** Provide installation instructions, software dependencies, and exact command-line or script steps to reproduce the tables, figures, or benchmarks in your paper.
* **Reproducible Data or Generators:** Include lightweight sample datasets or synthetic problem generators so reviewers and readers can run your code without needing proprietary or restricted data.
* **Pinned Dependencies:** Include a `requirements.txt`, `environment.yml`, `pyproject.toml`, or `Dockerfile` so others can recreate your computational environment reliably.

---

## Step 2: Archive a Permanent Snapshot via Zenodo

Because live GitHub repositories evolve over time, you must create a frozen, citable archive of the exact code version evaluated in your paper:

1. Log in to [Zenodo](https://zenodo.org/) using your GitHub account.
2. Open your Zenodo account settings, go to **GitHub**, and toggle your repository switch to **ON**.
3. Return to your GitHub repository and publish a new **Release** (for example, `v1.0.0`).
4. Zenodo will automatically archive that release and mint a permanent **Digital Object Identifier (DOI)** (for example, `10.5281/zenodo.1234567`).

---

## Step 3: Add a `CITATION.cff` File

Create a `CITATION.cff` file in the root directory of your GitHub repository so readers and automated tools can cite both your software and your journal article. Copy and customize the template below:

```yaml
cff-version: 1.2.0
message: "If you use this software, please cite both the software and the accompanying article."
title: "Your Repository or Algorithm Name"
authors:
  - family-names: "Your Last Name"
    given-names: "Your First Name"
version: 1.0.0
doi: 10.5281/zenodo.XXXXXXX
date-released: 2026-12-01
preferred-citation:
  type: article
  authors:
    - family-names: "Your Last Name"
      given-names: "Your First Name"
  title: "Your Paper Title"
  journal: "Journal of Global Institute for Optimization"
  year: 2026
```

---

## Step 4: Submit Your Links & Earn the "Code Verified" Badge

When emailing your manuscript to `optimization-institute@gmail.com` or submitting through our online form, include:

* **Live Code Repository:** Your GitHub repository URL (`https://github.com/username/repo-name`)
* **Archived Release DOI:** Your Zenodo DOI (`https://doi.org/10.5281/zenodo.XXXXXXX`)

### Editorial Verification & README Badge
Upon manuscript acceptance, our editorial team will clone your repository, run your reproduction steps to verify that the code executes as documented, and display a **Code Verified** badge on your published article page. We will also provide a Markdown badge you can paste into your GitHub `README.md` linking directly back to your published paper.

---

## Questions & Support

For questions about repository formatting, licensing, or reproducibility checks, contact the editorial office at `optimization-institute@gmail.com` or visit [optimization-institute.com](https://www.optimization-institute.com/).

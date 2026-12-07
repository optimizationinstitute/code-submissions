# GIO Code Verification & Reproducibility Hub (`gio-verify`)

[![License: AGPL v3](https://shields.io)](https://gnu.org)
[![GIO Verified Portal](https://shields.io)](https://github.io)

Welcome to the official open-source verification software and reproducibility hub for the **[Global Institute for Optimization (GIO)](https://www.optimization-institute.com/)** and the *Journal of Global Institute for Optimization*.

This repository houses **`gio-verify` (`gio_verify.py`)**—an open-source Python CLI and GitHub Actions verification pipeline—alongside the submission standards and **[Verified Optimization Portal](./portal/)** used to audit, benchmark, and link authors' GitHub repositories to peer-reviewed research and industry practitioner workshops.

> **For NSF Reviewers & Ecosystem Partners:** See [`ECOSYSTEM_OVERVIEW.md`](./ECOSYSTEM_OVERVIEW.md) and [`NSF_PESOSE.md`](./NSF_PESOSE.md) for our open-source infrastructure architecture, software supply-chain security roadmap, and long-term sustainability model.

---

## Quick Start: Run `gio-verify` Locally

Authors and reviewers can run the verification CLI on any local repository before submitting:

```bash
# Clone the GIO verification tool
git clone https://github.com
cd codesubmissions

# Run automated license, metadata, dependency, and benchmark checks
python gio_verify.py --repo /path/to/your-optimization-repo --output gio-verification-report.json
```

If your repository includes a benchmark script at `benchmarks/run_benchmark.py` (or you pass `--benchmark-cmd "python your_script.py"`), `gio_verify.py` executes it automatically and records the result in `gio-verification-report.json`.

---

## Submission Tracks: Choose Your Path

GIO supports two verification tracks—you do **not** need to submit an academic paper to get your optimization software verified and listed in our portal:

* **Track A — Paper + Code Submission:** Submit a peer-reviewed manuscript alongside your GitHub repository and Zenodo DOI.
* **Track B — Standalone Code Submission (No Paper Required):** Submit an open-source optimization library, solver, or benchmark tool directly for verification, listing in the [GIO Verified Portal](./portal/), and optional paid workshop co-teaching via [`portal/teach.html`](./portal/teach.html).

---

## Author Submission Workflow Overview

To promote reproducible science and open-source adoption, GIO links published entries directly to authors' external GitHub repositories. **You retain full ownership, control, and maintenance of your codebase**—the Institute does not fork, copy, or host your repository.

1. **Prepare** your public GitHub repository with an open-source license, documentation, and dependency manifest.
2. **Archive** a permanent, citable snapshot of your release via Zenodo.
3. **Add** a `CITATION.cff` file to your repository root.
4. **Verify & Submit** using `gio-verify` along with your live GitHub URL and Zenodo DOI.

---

## Step 1: Prepare Your Public GitHub Repository

Before submitting, verify that your repository is set to **Public** and includes:

* **An Open-Source License (`LICENSE`):** Include an Open Source Initiative (OSI)-approved license file (such as MIT, Apache 2.0, BSD-3-Clause, or GNU AGPL-3.0) in the root directory.
* **Clear Documentation (`README.md`):** Provide installation instructions, software dependencies, and exact command-line or script steps to reproduce the tables, figures, or benchmarks in your work.
* **Reproducible Data or Generators:** Include lightweight sample datasets or synthetic problem generators so reviewers and readers can run your code without needing proprietary or restricted data.
* **Pinned Dependencies:** Include a `requirements.txt`, `environment.yml`, `pyproject.toml`, or `Dockerfile` so others can recreate your computational environment reliably.

---

## Step 2: Archive a Permanent Snapshot via Zenodo

Because live GitHub repositories evolve over time, create a frozen, citable archive of the exact code version evaluated:

1. Log in to [Zenodo](https://zenodo.org/) using your GitHub account.
2. Open your Zenodo account settings, go to **GitHub**, and toggle your repository switch to **ON**.
3. Return to your GitHub repository and publish a new **Release** (for example, `v1.0.0`).
4. Zenodo will automatically archive that release and mint a permanent **Digital Object Identifier (DOI)** (for example, `10.5281/zenodo.1234567`).

---

## Step 3: Add a `CITATION.cff` File

Create a file named **`CITATION.cff`** (all uppercase) in the root directory of your GitHub repository so GitHub enables its built-in *"Cite this repository"* button and `gio-verify` can validate your metadata.

Choose the template that matches your submission track and **save it as `CITATION.cff`** in your repository root:

### Option A: Track A — Paper + Code (`citationA.cff`)
Use this template if your repository accompanies a manuscript submitted to the *Journal of Global Institute for Optimization*:

```yaml
cff-version: 1.2.0
message: "If you use this software, please cite both the software and the accompanying article."
title: "Your Repository or Algorithm Name"
authors:
  - family-names: "Your Last Name"
    given-names: "Your First Name"
version: 1.0.0
doi: 10.5281/zenodo.XXXXXXX
date-released: 2026-12-07
preferred-citation:
  type: article
  authors:
    - family-names: "Your Last Name"
      given-names: "Your First Name"
  title: "Your Paper Title"
  journal: "Journal of Global Institute for Optimization"
  year: 2026
```

### Option B: Track B — Standalone Code Only (`citationB.cff`)
Use [`CITATION-standalone.cff`](./CITATION-standalone.cff) if you are submitting standalone optimization software without an accompanying journal manuscript:

```yaml
cff-version: 1.2.0
message: "If you use this software, please cite it using these metadata."
title: "Your Optimization Library or Tool Name"
authors:
  - family-names: "Your Last Name"
    given-names: "Your First Name"
version: 1.0.0
doi: 10.5281/zenodo.XXXXXXX
date-released: 2026-12-07
```

---

## Step 4: Submit Your Links & Earn the "Code Verified" Badge

Email your submission details to `optimization-institute@gmail.com` (or open a verification request in this repository) with:

* **Submission Track:** Track A (Paper + Code) or Track B (Standalone Code Only)
* **Live Code Repository:** Your GitHub repository URL (`https://github.com`)
* **Archived Release DOI:** Your Zenodo DOI (`https://doi.org`)
* **Manuscript File:** *(Track A only)*

### Editorial Verification & README Badge
Our review team runs the `gio-verify` pipeline against your repository to confirm license compliance, metadata integrity, and reproducible benchmark execution. Verified repositories are listed in the **[GIO Verified Optimization Portal](./portal/)** and receive this Markdown badge to display at the top of their GitHub `README.md`:

```markdown
[![GIO Code Verified](https://shields.io)](https://github.io)
```

---

## Repository Structure

* `gio_verify.py` — Open-source CLI for automated repository, license, citation, dependency, and benchmark verification.
* `.github/workflows/gio-verify.yml` — Automated GitHub Actions workflow for continuous reproducibility checking.
* `portal/` — Searchable [GIO Verified Optimization Portal](./portal/) (`index.html`, `registry.json`, and instructor sign-up form `teach.html`).
* `ECOSYSTEM_OVERVIEW.md` — Technical overview of GIO's open-source ecosystem architecture, security roadmap, and sustainability model.
* `NSF_PESOSE.md` — NSF PESOSE Track 1 proposal architecture, customer discovery plan, and budget framework.
* `CITATION.cff` & `CITATION-standalone.cff` — Citation metadata files and author starter templates.
* `requirements.txt` — Python environment dependencies.
* `LICENSE` — GNU Affero General Public License v3.0 (AGPL-3.0).

---

## License & Contact

This verification software and documentation are licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)** — see the [`LICENSE`](./LICENSE) file for details.

For questions about repository formatting, licensing, or reproducibility checks, contact `optimization-institute@gmail.com` or visit [optimization-institute.com](https://www.optimization-institute.com/).

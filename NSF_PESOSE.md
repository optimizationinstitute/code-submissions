# NSF PESOSE Track 1 ($300,000) Proposal Architecture

**Solicitation:** NSF 26-506 — Pathways to Enable Secure Open-Source Ecosystems (PESOSE)  
**Track:** Track 1 — Scope & Plan ($300,000 / 12 Months)  
**Proposing Organization:** Global Institute for Optimization (GIO)  
**Repository:** [code-submissions](https://github.com/optimizationinstitute/code-submissions)  
**Website:** [https://optimization-institute.com](https://optimization-institute.com)  

---

## 1. One-Page Project Summary

**Project Title:** *PESOSE: Track 1: Scoping a Secure, Reproducible Open-Source Optimization Ecosystem for Supply Chain and Logistics Decision Systems*  
**Proposing Organization:** Global Institute for Optimization (GIO)  

### Overview
Open-source mathematical optimization and operations research (OR) tools hold transformative potential for supply chain resilience, freight routing, inventory allocation, and industrial scheduling. However, a severe translation gap prevents mid-sized supply chain and logistics enterprises from adopting academic and community-developed open-source solvers. Published repositories frequently suffer from missing dependency manifests, unverified computational benchmarks, ambiguous open-source licensing, and unvetted software supply-chain vulnerabilities. Academic and independent algorithm developers also lack standardized governance, security tooling, and practitioner training channels to turn standalone repositories into durable ecosystems.

The **Global Institute for Optimization (GIO)** proposes a 12-month **PESOSE Track 1** scoping and planning project. It will translate GIO's existing open-source verification CLI and GitHub Actions suite (**`gio-verify`**, AGPL-3.0) and its curated discovery portal into a secure, community-governed ecosystem anchored initially in **supply chain and logistics analytics**. Building on baseline customer discovery initiated through the NSF Mid-Atlantic Regional I-Corps Hub, GIO will:

1. Conduct extensive stakeholder discovery across supply chain analytics managers, enterprise IT security gatekeepers, and open-source OR developers.
2. Design software supply-chain security standards, including automated Software Bill of Materials (SBOM) generation, CVE dependency auditing, and containerized benchmark verification.
3. Establish a self-sustaining financial model that combines 100% open-access verification infrastructure with paid practitioner workshops.

### Intellectual Merit
This project advances the science and engineering of open-source research software ecosystems by establishing formal, automated verification and security-governance protocols tailored to mathematical optimization. Unlike general-purpose package indexes or passive preprint aggregators, mathematical optimization software requires domain-specific validation of solver convergence, numerical reproducibility across problem instances, and license compatibility (e.g., AGPL-3.0, MIT, Apache 2.0) prior to enterprise deployment. Through `gio-verify` and permanent Zenodo DOI archival integration, GIO creates an extensible verification architecture that links peer-reviewed methodology and standalone open-source repositories without centralized code-hosting bottlenecks. Track 1 engineering and threat-modeling activities will define the technical specifications for deterministic benchmark execution, SBOM attestation, and vulnerability scanning required to scale into a full PESOSE Track 2/3 ecosystem.

### Broader Impacts
Lowering barriers to verified open-source optimization democratizes access to advanced decision-support tools for small and mid-sized U.S. logistics, manufacturing, and transportation organizations that cannot afford $50,000+ proprietary commercial solver licenses. By pairing automated reproducibility certification with hands-on practitioner workshops led by verified tool authors and domain instructors, GIO accelerates workforce upskilling in Python-based operations research and AI-integrated optimization. All verification tools, security schemas, and benchmark suites developed under this award will remain publicly accessible under open-source licenses, strengthening national supply-chain efficiency, reproducible computational science, and industry-academia collaboration.

---

## 2. Project Description & Ecosystem Architecture

### 2.1 Vision, Background & Existing Open-Source Product
Mathematical optimization underpins critical national infrastructure across freight logistics, inventory management, energy dispatch, and healthcare scheduling. Despite rapid algorithmic advances in Python-based algebraic modeling (e.g., Pyomo, PuLP, SciPy) and open-source solvers, industry adoption lags behind academic output. Academic repositories frequently break out of the box, lack pinned environments, or fail enterprise IT security reviews. Corporate-owned aggregators (such as Meta's *Papers With Code*, which was shut down in July 2025) demonstrate the fragility of centralized, non-independent indexes.

To address this gap, GIO developed and released **`gio-verify`** (`gio_verify.py` and `.github/workflows/gio-verify.yml`, licensed under GNU AGPL-3.0) alongside the **GIO Verified Optimization Portal** (`https://github.com`). Rather than assuming the maintenance liability of hosting third-party source code, GIO operates a decentralized certification architecture:

1. **Automated Reproducibility & Compliance Auditing (`gio_verify.py` v0.1):** Runs directly in author repositories via GitHub Actions to verify:
   - OSI-approved licenses (`LICENSE`)
   - standardized citation metadata (`CITATION.cff`)
   - permanent archival Digital Object Identifiers via Zenodo (`10.5281/zenodo...`)
   - explicit dependency manifests (`requirements.txt`, `pyproject.toml`, `environment.yml`)
   - automated benchmark execution (`benchmarks/run_benchmark.py`)
2. **Dual-Track Ecosystem Intake:** Supports both **Track A (Paper + Code)**, linked to GIO's open-access publishing initiative (launched with *Edition 0* covering Pyomo graph optimization, dynamic networks, and combinatorial routing), and **Track B (Standalone Code)**, enabling independent developers and practitioners to earn a **GIO Code Verified** badge without writing a formal manuscript.
3. **Curated Discovery & Training Funnel (`portal/`):** Displays verified tools with domain filtering, one-click BibTeX citations, Zenodo DOIs, and direct pathways to practitioner training.

### 2.2 Supply Chain & Logistics Beachhead Strategy
In alignment with guidance from the **NSF Mid-Atlantic I-Corps Hub**, GIO narrows its initial ecosystem translation scope from general optimization to a high-need beachhead: **supply chain, logistics, and operations analytics teams** integrating deterministic solvers with machine learning and AI decision workflows.

#### Stakeholder Hypotheses & Customer Discovery Framework
* **Segment 1 — Supply Chain & Analytics Managers (Economic Buyers):** Managers at mid-sized logistics firms, manufacturers, and regional defense/federal contractors often rely on suboptimal spreadsheets or struggle with high recurring commercial solver fees. While open-source Python tools are attractive, managers hesitate to approve them because teams waste weeks debugging broken academic repositories and lack structured implementation training. Discovery interviews validate willingness to allocate corporate L&D budgets ($600–$1,200/seat) and team training funds ($6,000–$15,000/engagement) for hands-on workshops built around verified open-source solvers.
* **Segment 2 — Enterprise IT & Security Gatekeepers (Adoption Enablers):** IT security leads require verifiable Software Bills of Materials (SBOMs), clean transitive dependency scans (CVEs), and clear copyleft vs. permissive licensing guidance before approving open-source optimization libraries for production.
* **Segment 3 — Open-Source OR Researchers & Tool Authors (Ecosystem Contributors):** Graduate researchers and independent solver developers seek visibility, citation credit, and real-world industry adoption for repositories that otherwise stall after publication. Authors run `gio-verify` and mint Zenodo DOIs to earn a **GIO Code Verified** badge and may opt in via `portal/teach.html` to co-teach paid practitioner workshops.

### 2.3 Track 1 Scope of Work & Security Roadmap (12-Month Workplan)
Track 1 funds the socio-technical scoping, security governance architecture, and pilot validation needed to transition `gio-verify` from a v0.1 reproducibility checker into a secure, scalable ecosystem platform.

* **Objective 1: Expanded Ecosystem Discovery & PESOSE I-Corps Execution (Months 1–5).** Conduct 60–80 structured discovery interviews across supply chain executives, IT security architects, and open-source solver maintainers, supplemented by mandatory **I-Corps for PESOSE** training, to finalize ecosystem governance charters and security acceptance criteria.
* **Objective 2: Software Supply-Chain Security & Benchmark Architecture (Months 4–9).** Design and prototype `gio-verify` v1.0 specifications with contracted open-source security and DevOps specialists:
  * **Automated SBOM Generation:** Integrating CycloneDX/SPDX manifest generation into `gio-verify.yml`.
  * **CVE Vulnerability & License Risk Auditing:** Embedding automated dependency scanning (`pip-audit` / `osv-scanner`) and clear license-compatibility reporting (distinguishing AGPL-3.0, GPL, MIT, and Apache 2.0 obligations for corporate legal teams).
  * **Standardized Supply-Chain Benchmark Suites:** Defining reproducible routing, network-flow, and inventory-optimization problem instances so repositories are evaluated on consistent runtime and optimality metrics.
* **Objective 3: Pilot Onboarding, Governance & Workshop Validation (Months 8–12).** Onboard 10–15 external supply-chain optimization repositories into the verified portal, convene an external Practitioner & Maintainer Advisory Board, and deliver pilot practitioner workshops to validate pricing, curriculum effectiveness, and conversion metrics for a future PESOSE Track 2 ($1.5M) expansion proposal.

### 2.4 Governance, Coordinated Vulnerability Disclosure & Code of Conduct
To foster a trustworthy, community-driven open-source ecosystem, GIO establishes transparent governance policies:

* **Community Governance & Advisory Board:** Ecosystem standards, benchmark suites, and verification criteria are reviewed quarterly by an external Advisory Board comprising supply chain practitioners, academic OR researchers, and open-source maintainers. All verification rule updates are proposed via public GitHub Pull Requests with transparent release notes.
* **Coordinated Vulnerability Disclosure (CVD) Policy:** Security vulnerabilities discovered in `gio-verify` or reported against portal-listed repositories follow a 90-day coordinated disclosure protocol via a dedicated security contact (`SECURITY.md`), ensuring upstream maintainers can patch dependencies and publish updated Zenodo releases before public advisories are issued.
* **Contributor Code of Conduct:** GIO adopts the Contributor Covenant Code of Conduct across all repositories, workshops, and community forums to ensure an inclusive, respectful, and harassment-free environment for researchers, students, and industry practitioners.

### 2.5 Financial Sustainability Plan
To guarantee that GIO's open-source infrastructure remains permanently free without relying indefinitely on federal grants, GIO implements a dual-layer sustainability model:

* **Open-Access Infrastructure Layer (100% Free):** `gio-verify`, security schemas, benchmark datasets, and peer-reviewed articles remain open-source and free to all researchers and practitioners.
* **Revenue-Generating Training Layer (Self-Sustaining):** GIO monetizes last-mile enterprise adoption through paid practitioner cohorts ($600–$1,200/seat) and custom corporate team workshops ($6,000–$15,000). External verified authors can opt in via `portal/teach.html` to co-teach workshops around their tools under a 65% GIO / 35% Instructor revenue-share model (subject to a 5-seat minimum enrollment threshold). Projected revenue from 6–8 annual workshops ($75,000–$120,000/year) provides durable funding for ongoing security auditing, portal maintenance, and community governance post-Track 1.

### 2.6 Results from Prior NSF Support
The Principal Investigator and the Global Institute for Optimization have not received prior NSF support.

---

## 3. Track 1 Resource Allocation Overview ($300,000 / 12 Months)

To execute Track 1 efficiently as a lean independent institute without institutional overhead bloat, the $300,000 budget is allocated across four functional areas in accordance with NSF 26-506 and 2 CFR § 200 guidelines:

| Budget Category | Scope & Purpose | Allocation ($) |
|---|---|---|
| Principal Investigator Effort & Fringe | Leadership of ecosystem governance, 60–80 I-Corps discovery interviews, Advisory Board coordination, and workshop curriculum design | $87,840 |
| Contracted Technical & Security Specialists | 1099 Open-Source Security/CI Engineer (SBOM, CVE scanning, container benchmarks) & Portal/Zenodo Integration Developer | $133,000 |
| PESOSE I-Corps & Ecosystem Travel | Mandatory I-Corps for PESOSE training workshops, industry discovery site visits, and INFORMS contributor outreach | $30,000 |
| Cloud Infrastructure & Dissemination | Containerized CI/CD benchmark runners, vulnerability database APIs, DOI metadata infrastructure, and pilot workshop materials | $10,030 |
| Indirect Costs (F&A) | Standard 15% de minimis indirect cost rate on Modified Total Direct Costs ($260,870 MTDC per 2 CFR § 200.414(f)) | $39,130 |
| **TOTAL REQUEST** | 12-Month Track 1 Scoping & Planning Award | **$300,000** |

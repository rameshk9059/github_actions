# Session 5: CI Security Scanning with GitHub Actions

Welcome to Session 5 of **FreeCodes In Telugu**. This repository contains simple examples of automated Python checks, secret scanning, Docker image scanning, and SBOM generation.

All explanations and code comments are in English.

## Learning objectives

You will learn to:
1. Run Python tests with **pytest**.
2. Check Python code with **Ruff**.
3. Scan Python source code with **Bandit**.
4. Audit dependencies with **pip-audit**.
5. Search for exposed credentials with **Gitleaks**.
6. Build and scan a Docker image with **Trivy**.
7. Generate a **CycloneDX Software Bill of Materials (SBOM)**.

## Repository structure

```text
session_5/
├── .github/
│   └── workflows/
│       ├── python-ci-security.yml
│       ├── secret-scan.yml
│       └── container-security-scan.yml
├── src/
│   └── app.py
├── tests/
│   └── test_app.py
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

GitHub Actions discovers workflow files inside `.github/workflows/`.

## Key concepts

- **CI (Continuous Integration):** Automatically checks code when changes are pushed or a pull request is opened.
- **Workflow:** An automated process defined in a YAML file.
- **Job:** A group of steps executed on a runner.
- **Step:** One command or reusable action in a job.
- **Runner:** The machine that executes a job. These examples use GitHub-hosted Ubuntu runners.
- **pytest:** Runs automated tests to check application behavior.
- **Ruff:** Checks Python code for style issues and common mistakes.
- **Bandit:** Performs static analysis to identify common security issues in Python source code.
- **pip-audit:** Checks Python dependencies against known vulnerability information.
- **Gitleaks:** Searches repository files and Git history for strings that resemble secrets.
- **Docker image:** A packaged filesystem and configuration used to create containers.
- **Trivy:** Scans container images and filesystems for known vulnerabilities and other security findings.
- **SBOM:** A Software Bill of Materials is an inventory of software components.
- **CycloneDX:** A standard format used to represent an SBOM.

A scan helps identify potential problems; a successful scan does not prove that software is completely secure.

## Requirements

- A GitHub account and Git.
- Python 3.12 or later for local Python commands.
- Docker Desktop or Docker Engine for the optional local Docker exercise.

You do not need to install the scanning tools locally to run the workflows on GitHub.

## Upload the project to GitHub

1. Create a repository named `session-5-ci-security`.
2. Copy the files while keeping the folder structure shown above.
3. From the project root, run:

```bash
git init
git add .
git commit -m "Add Session 5 CI security demo"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/session-5-ci-security.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use your actual repository URL.

## Workflow 1: Python CI and security checks

File: `.github/workflows/python-ci-security.yml`

This workflow runs on pushes to `main`, pull requests targeting `main`, and manual runs. It checks out the code, installs Python 3.12, installs the tools, and runs pytest, Ruff, Bandit, and pip-audit in sequence.

### Test it

1. Push the files to GitHub.
2. Open the repository and select **Actions**.
3. Select **Python CI and Security Checks**.
4. Open the latest run and inspect each step in the job.

Expected results:
- pytest should report three passing tests.
- Ruff should finish without lint errors.
- Bandit should complete its scan.
- pip-audit should complete the dependency audit.

A tool may fail the workflow when it finds an issue. Read the log to identify the finding.

### Practice a test failure

Temporarily change an expected value in `tests/test_app.py`, commit, and push. pytest should fail because the expected and actual results differ. Restore the original test afterward.

## Workflow 2: Secret scanning with Gitleaks

File: `.github/workflows/secret-scan.yml`

This workflow scans the repository on pushes, pull requests, and manual runs. The checkout uses `fetch-depth: 0` so Gitleaks can inspect the available Git history.

### Test it

1. Push the project to GitHub.
2. Open **Actions**.
3. Select **Secret Scan**.
4. Open the latest run and inspect the Gitleaks step.

Never add a real password, API key, token, or credential as a test. If you want to experiment, use an obviously fake placeholder such as `EXAMPLE_API_KEY_NOT_REAL_1234567890`. Detection depends on the scanner rules and context, so a placeholder is not guaranteed to trigger a finding.

If a real credential is exposed, revoke it, rotate it, review relevant logs, and follow your incident response process. Deleting it from the latest file does not make it safe again.

## Workflow 3: Docker scan and CycloneDX SBOM

File: `.github/workflows/container-security-scan.yml`

This workflow builds the Docker image, scans it with Trivy, generates a CycloneDX JSON SBOM from the repository filesystem, and uploads the SBOM as a workflow artifact.

The image scan is configured to fail on HIGH or CRITICAL findings that are not marked as unfixed. The SBOM generation step uses an exit code of zero so the inventory can still be created when scan findings exist.

### Test it

1. Push the project to GitHub.
2. Open **Actions**.
3. Select **Docker Image Scan and SBOM**.
4. Open the latest run and inspect the image scan and SBOM steps.
5. After the run completes, find the **Artifacts** section.
6. Download `session-5-cyclonedx-sbom` and open `sbom.cdx.json`.

Expected results:
- The Docker image builds.
- Trivy prints image scan results.
- The SBOM file is generated.
- The artifact is available to download.

A failing Trivy image scan is a security finding to investigate, not necessarily a YAML syntax problem. The SBOM is an inventory, not a security certificate.

## Run Python checks locally (optional)

Run these commands from the repository root:

```bash
python -m pip install --upgrade pip
pip install pytest ruff bandit pip-audit
pytest -v
ruff check .
bandit -r src
pip-audit -r requirements.txt
```

## Build and run Docker locally (optional)

```bash
docker build -t session-5-demo:local .
docker run --rm session-5-demo:local
```

Expected output:

```text
Hello, GitHub Actions!
```

## Common issues

| Problem | What to check |
|---|---|
| Workflow is not visible | Confirm the YAML file is under `.github/workflows/`. |
| Workflow does not start | Check the branch and event filters, or use `workflow_dispatch`. |
| pytest cannot import the app | Run commands from the repository root and confirm `src/app.py` exists. |
| Ruff reports an issue | Read the file and line in the output, fix it, and push again. |
| Bandit reports a finding | Review the finding and decide whether the code should change. |
| pip-audit reports a vulnerable dependency | Identify the package and update to a safe compatible version. |
| Gitleaks finds a real secret | Revoke and rotate the credential immediately. |
| Trivy reports vulnerabilities | Review the affected package or base image and update where appropriate. |
| Docker is unavailable locally | Start Docker Desktop or run the workflow on GitHub. |
| SBOM artifact is missing | Check whether SBOM generation and artifact upload succeeded. |

## Beginner practice tasks

1. Add a new function to `src/app.py` and write a pytest test for it.
2. Introduce a formatting issue and observe Ruff's output. Fix it afterward.
3. Read a Bandit finding and explain why it matters.
4. Review pip-audit output and identify the dependencies it checked.
5. Run Gitleaks on a test branch using fake sample data only.
6. Change the Docker base image tag and compare Trivy results.
7. Download the SBOM and identify three fields in its JSON structure.
8. Trigger each workflow manually using **Run workflow**.

## Official documentation

- [GitHub Actions](https://docs.github.com/en/actions)
- [Workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [GitHub-hosted runners](https://docs.github.com/en/actions/using-github-hosted-runners/about-github-hosted-runners)
- [pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)
- [Bandit](https://bandit.readthedocs.io/)
- [pip-audit](https://pypi.org/project/pip-audit/)
- [Gitleaks](https://github.com/gitleaks/gitleaks)
- [Trivy](https://trivy.dev/latest/)
- [CycloneDX](https://cyclonedx.org/)
- [Docker](https://docs.docker.com/)

## Important notes

- These examples are intentionally small and educational.
- Scanner results can change as vulnerability databases are updated.
- Third-party actions use version tags here for readability. Before production use, review each action and consider pinning it to a verified full commit SHA.
- GitHub-hosted runner availability and usage limits depend on your GitHub plan and repository configuration.
- Do not bypass security findings without understanding and documenting the reason.

Created for **FreeCodes In Telugu — GitHub Actions Session 5**.

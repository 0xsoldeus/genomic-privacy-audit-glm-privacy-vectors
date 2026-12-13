# Security Policy

I work on privacy auditing and model evaluation, so I take vulnerabilities in the project tooling and the handling of sensitive information seriously. I want security reports to reach me without exposing a researcher, contributor, or system to unnecessary risk.

## What I maintain

I maintain the repository's original analysis checker, documentation, and GitHub Actions workflows on the default branch. I currently support security fixes against the latest `main` branch only. I have not published a separately maintained stable release.

| Area | Current status |
|---|---|
| `main` branch, original scripts and workflows | In scope for security reports |
| Older commits and unpublished experimental environments | Best effort, not maintained releases |
| Upstream GLM-Memorization and other third-party software | Report directly to the upstream maintainers |
| The pilot's scientific claims or statistical interpretation | Use a research issue or pull request, not a security advisory |

## What I would like reported privately

Please report credible issues involving:

- Arbitrary code execution, command injection, or unsafe handling of external inputs in scripts or CI.
- Exposed tokens, credentials, secrets, or supply-chain compromises.
- Malicious dependencies or unsafe install, build, and execution instructions.
- Accidental release or improper processing of private or identifiable genomic data.
- Vulnerabilities that could put users of this repository at risk if publicly demonstrated before a fix.

A correction to the FAR formula, an incorrect reference, or a dispute about novelty is a research-quality issue rather than a security vulnerability. I welcome those issues publicly.

## How to report

1. Check the repository's **Security** tab for a **Report a vulnerability** option. If private vulnerability reporting is enabled, please use it.
2. If that option is unavailable, check my GitHub profile for a private contact method. I have not published a dedicated security mailbox for this project.
3. If no private contact method is available, open a GitHub issue that asks me to arrange private contact. **Do not** post exploit code, secrets, sensitive genetic data, or a working proof of concept in that issue.

I would find the affected file or workflow, a concise impact explanation, reproduction conditions, and a safe, minimal demonstration useful. Please redact secrets and personal data. Do not test on other people's systems or real patient data without authorization.

## How I will handle a report

I will try to acknowledge and assess the report, reproduce it using safe inputs, and prepare a fix or mitigation. If I can validate an issue, I will coordinate disclosure with the reporter and credit them if they want public acknowledgement.

I cannot promise a response or patch within a fixed number of days, and I will not claim that a vulnerability is fixed until I have evidence for the fix. If I cannot reproduce a finding, I will explain which evidence is missing.

## Data and responsible research

My published pilot uses synthetic sequences. I do not request clinical records, identifiable genomic material, or credentials to investigate a vulnerability. Please use synthetic or appropriately sanitized data in examples.

For conduct or harassment reports, I use [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). For normal research contributions, see [CONTRIBUTING.md](CONTRIBUTING.md).

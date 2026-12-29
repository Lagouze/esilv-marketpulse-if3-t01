# MarketPulse — Final Submission

## 1. Project overview

MarketPulse is an educational financial dashboard
focused on NVIDIA, AMD and the Nasdaq-100.

The application combines market data acquisition,
data normalization, financial analytics and an
interactive Dash dashboard.

## 2. Repository and documentation

- [GitHub repository](https://github.com/Lagouze/esilv-marketpulse-if3-t01)
- [README](../README.md)
- [Project scope](PROJECT_SCOPE.md)
- [Issues](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues)
- [Pull requests](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pulls)
- [GitHub Actions](https://github.com/Lagouze/esilv-marketpulse-if3-t01/actions)

## 3. Project tracking

| Issue | Workstream |
| --- | --- |
| [#1](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/1) | Project scope |
| [#2](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/2) | Project foundations |
| [#3](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/3) | Yahoo Finance data acquisition |
| [#4](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/4) | Financial analytics |
| [#5](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/5) | Dash application |
| [#6](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/6) | Continuous integration |
| [#7](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/7) | Final integration and reproducibility |
| [#8](https://github.com/Lagouze/esilv-marketpulse-if3-t01/issues/8) | Final submission |

## 4. Development and collaboration

| Pull request | Author | Contribution |
| --- | --- | --- |
| [#9](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/9) | Liel2201 | Initial project scope |
| [#10](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/10) | Lagouze | Project foundations |
| [#11](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/11) | Liel2201 | Yahoo Finance provider and tests |
| [#12](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/12) | Lagouze | Financial analytics |
| [#13](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/13) | user-asus | Interactive dashboard and tests |
| [#14](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/14) | oranedlrch | Continuous integration |
| [#15](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/15) | oranedlrch | Final integration and documentation |
| [#16](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/16) | oranedlrch | Individual evidence |
| [#17](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/17) | oranedlrch | Collective final submission |
| [#18](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/18) | user-asus | Individual evidence |
| [#19](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/19) | user-asus | Individual evidence link |
| [#20](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/20) | Lagouze | Individual evidence |
| [#21](https://github.com/Lagouze/esilv-marketpulse-if3-t01/pull/21) | Liel2201 | Individual evidence |

All pull requests listed above were merged
following peer approval.

Review details are available in the corresponding
GitHub pull requests.

## 5. Quality assurance

The project uses GitHub Actions with Python 3.12.

The CI workflow includes:

- Ruff lint checks.
- Ruff formatting checks.
- Automated unit tests.

The latest main-branch CI runs observed during
the audit on 2026-12-29 were successful.

The reproducibility evidence records 17 successful
unit tests.

Final CI status must be checked again before submission.

## 6. Versioning

The validated application version is:

- Git tag: `v1.0.0`
- Commit: `d050515d16159f41d9b7667bb4019102e66fe414`
- [Tagged version](https://github.com/Lagouze/esilv-marketpulse-if3-t01/tree/v1.0.0)

The individual evidence was added to main after
the application version was tagged.

No separate GitHub Release was present during
the audit. The existing Git tag is preserved.

## 7. Reproducibility

Installation and execution instructions are
available in the [README](../README.md).

Validation commands:

```bash
python -m pytest -q
ruff check .
ruff format --check .
```

Available reproducibility evidence:

- [Clean-clone validation](evidence/oranedlrch/reproducibility/clean-clone-validation.txt)
- [Version v1.0.0 validation](evidence/oranedlrch/reproducibility/v1.0.0-validation.txt)

## 8. Dashboard evidence

The following screenshot documents the dashboard
validation performed during final integration.

![Dashboard validation](evidence/oranedlrch/screenshots/dashboard-validation.png)

## 9. Individual contributions

Each team member is responsible for providing
and validating their own contribution evidence.

| GitHub account | Main workstream | Evidence status |
| --- | --- | --- |
| Liel2201 | Project scope and market data | [Available](evidence/liel2201/CONTRIBUTION.md) |
| Lagouze | Foundations and financial analytics | [Available](evidence/Lagouze/CONTRIBUTION.md) |
| user-asus | Dashboard and tests | [Available](evidence/user-asus/CONTRIBUTION.md) |
| oranedlrch | CI and final integration | [Available](evidence/oranedlrch/CONTRIBUTION.md) |

## 10. Known limitations

- Market data availability depends on Yahoo Finance.
- The application uses daily rather than real-time data.
- The dashboard focuses on NVIDIA, AMD and the Nasdaq-100.
- The application is intended for educational purposes.

## 11. Final submission checklist

- [x] Repository and project scope identified.
- [x] Development issues and pull requests documented.
- [x] Official application version identified.
- [x] Successful CI runs observed.
- [x] Reproducibility evidence available.
- [x] Dashboard screenshot available.
- [x] Orane's individual evidence merged.
- [x] Remaining individual evidence collected.
- [ ] Issue #2 completion reviewed by its assignee.
- [ ] Final submission requirements checked by the team.
- [ ] Final CI status verified after all merges.
- [ ] Collective submission reviewed and validated.
- [ ] Final submission completed.

This document is a collective submission index. It does not replace individual contribution evidence.

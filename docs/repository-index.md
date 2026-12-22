<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/repository-index.md)</sub>

# repository index

every file in this repository and its purpose.

## start here

| file | purpose |
|---|---|
| [README.md](../README.md) | user guide and technical investigation, in English |
| [README.fr.md](../README.fr.md) | user guide and technical investigation, in French |
| [llms.txt](../llms.txt) | compact index for AI tools |
| [SECURITY.md](../SECURITY.md) | safe use of certificates and logs, and how to report personal data |
| [LICENSE](../LICENSE) | MIT License for original code; text and drawings are under CC BY 4.0 |
| [.gitignore](../.gitignore) | keeps raw captures and local build files out of the repository |

## documents in English

| file | purpose |
|---|---|
| [docs/faq.md](../docs/faq.md) | short answers |
| [docs/certificate-verification.md](../docs/certificate-verification.md) | fingerprint and signature checks |
| [docs/technical-analysis.md](../docs/technical-analysis.md) | root cause, error codes, experiment, registration and call |
| [docs/investigation.md](../docs/investigation.md) | method, hypotheses and corrections |
| [docs/reproduction.md](../docs/reproduction.md) | tools, exit codes and tests |
| [docs/vendor-report.md](../docs/vendor-report.md) | report for Fizz and Videotron engineers |
| [docs/privacy.md](../docs/privacy.md) | what was changed in the evidence |
| [docs/repository-index.md](../docs/repository-index.md) | file index in English |

## documents in French

| file | purpose |
|---|---|
| [docs/fr/faq.md](../docs/fr/faq.md) | short answers |
| [docs/fr/certificate-verification.md](../docs/fr/certificate-verification.md) | fingerprint and signature checks |
| [docs/fr/technical-analysis.md](../docs/fr/technical-analysis.md) | root cause and experiment |
| [docs/fr/investigation.md](../docs/fr/investigation.md) | method and hypotheses |
| [docs/fr/reproduction.md](../docs/fr/reproduction.md) | tools and tests |
| [docs/fr/vendor-report.md](../docs/fr/vendor-report.md) | report for the operator |
| [docs/fr/privacy.md](../docs/fr/privacy.md) | what was changed in the evidence |
| [docs/fr/repository-index.md](../docs/fr/repository-index.md) | file index in French |

## evidence

| file | purpose |
|---|---|
| [evidence/README.md](../evidence/README.md) | sources and masking, in English |
| [evidence/README.fr.md](../evidence/README.fr.md) | sources and masking, in French |
| [evidence/logs/tls-failure.log](../evidence/logs/tls-failure.log) | de-identified excerpt of a failed request |
| [evidence/logs/entitlement-success.log](../evidence/logs/entitlement-success.log) | de-identified excerpt of a successful request |
| [evidence/tls/server-chain-check.txt](../evidence/tls/server-chain-check.txt) | check of the server’s chain |
| [evidence/tls/server-leaf-certificate.txt](../evidence/tls/server-leaf-certificate.txt) | server certificate details |
| [evidence/tls/intermediate-certificate.txt](../evidence/tls/intermediate-certificate.txt) | intermediate certificate details |
| [evidence/screenshots/activation-error.png](../evidence/screenshots/activation-error.png) | the iOS message |
| [evidence/screenshots/activation-pending.png](../evidence/screenshots/activation-pending.png) | Fizz activation page |
| [evidence/screenshots/wifi-fizz-label.png](../evidence/screenshots/wifi-fizz-label.png) | carrier name after activation |
| [evidence/screenshots/ims-status.png](../evidence/screenshots/ims-status.png) | IMS status |

## certificate

| file | purpose |
|---|---|
| [certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt](../certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt) | DigiCert’s public intermediate, DER format; it belongs to DigiCert and is not under the MIT License |

## tools and tests

| file | purpose |
|---|---|
| [tools/check-tls-chain.sh](../tools/check-tls-chain.sh) | checks whether a server sends a complete chain |
| [tools/verify-intermediate.sh](../tools/verify-intermediate.sh) | checks the bundled certificate |
| [tools/filter-ios-log.py](../tools/filter-ios-log.py) | extracts activation events and masks common identifiers |
| [tools/ike-probe.py](../tools/ike-probe.py) | checks the gateway’s first reply |
| [tests/run.sh](../tests/run.sh) | tests the shell tools and runs all other offline tests |
| [tests/test_ike_probe.py](../tests/test_ike_probe.py) | IKE reply parsing |
| [tests/test_filter.py](../tests/test_filter.py) | log masking and removal of times |
| [tests/test_docs.py](../tests/test_docs.py) | links, translations, evidence and privacy |

## website source, not published

| file | purpose |
|---|---|
| [_config.yml](../_config.yml) | site address, titles, descriptions and languages |
| [_layouts/default.html](../_layouts/default.html) | page layout and metadata |
| [assets/site.css](../assets/site.css) | styles, light and dark |
| [sitemap.xml](../sitemap.xml) | page list with language alternates |
| [robots.txt](../robots.txt) | points crawlers to the sitemap |
| [google1e8c7f6d319b09e3.html](../google1e8c7f6d319b09e3.html) | site ownership file for Google Search Console |

## artwork

| illustration | English | Français |
|---|---|---|
| main banner | [SVG](../assets/en/banner.svg), [mobile](../assets/en/banner-mobile.svg) | [SVG](../assets/fr/banner.svg), [mobile](../assets/fr/banner-mobile.svg) |
| heading of the user guide | [SVG](../assets/en/part-1.svg), [mobile](../assets/en/part-1-mobile.svg) | [SVG](../assets/fr/part-1.svg), [mobile](../assets/fr/part-1-mobile.svg) |
| heading of the investigation | [SVG](../assets/en/part-2.svg), [mobile](../assets/en/part-2-mobile.svg) | [SVG](../assets/fr/part-2.svg), [mobile](../assets/fr/part-2-mobile.svg) |
| certificate chain | [SVG](../assets/en/chain.svg), [mobile](../assets/en/chain-mobile.svg) | [SVG](../assets/fr/chain.svg), [mobile](../assets/fr/chain-mobile.svg) |
| activation before the workaround | [SVG](../assets/en/flow-failure.svg), [mobile](../assets/en/flow-failure-mobile.svg) | [SVG](../assets/fr/flow-failure.svg), [mobile](../assets/fr/flow-failure-mobile.svg) |
| activation with the intermediate installed | [SVG](../assets/en/flow-fixed.svg), [mobile](../assets/en/flow-fixed-mobile.svg) | [SVG](../assets/fr/flow-fixed.svg), [mobile](../assets/fr/flow-fixed-mobile.svg) |
| controlled experiment | [SVG](../assets/en/experiment.svg), [mobile](../assets/en/experiment-mobile.svg) | [SVG](../assets/fr/experiment.svg), [mobile](../assets/fr/experiment-mobile.svg) |
| social preview, 1280 x 640 | [SVG](../assets/en/social-preview.svg), [PNG](../assets/en/social-preview.png) | [SVG](../assets/fr/social-preview.svg), [PNG](../assets/fr/social-preview.png) |

icons: [alert](../assets/icons/alert.svg), [check](../assets/icons/check.svg), [download](../assets/icons/download.svg), [help](../assets/icons/help.svg), [phone](../assets/icons/phone.svg), [remove](../assets/icons/remove.svg), [search](../assets/icons/search.svg), [shield](../assets/icons/shield.svg), [toggle](../assets/icons/toggle.svg). divider: [SVG](../assets/divider.svg).

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

[back to the main README](../README.md)

</div>

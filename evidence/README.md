<sub>[guide and overview](../README.md) · [repository index](../docs/repository-index.md) · [evidence](README.md) · **English** | [Français](README.fr.md)</sub>

# evidence

these files support the findings in the [technical analysis](../docs/technical-analysis.md). they describe one iPhone and one server address. the logs are de-identified and shortened. [what was changed](../docs/privacy.md).

## logs

| file | shows |
|---|---|
| [tls-failure.log](logs/tls-failure.log) | a request without the intermediate: `MissingIntermediate`, `-9807` and `-1202` |
| [entitlement-success.log](logs/entitlement-success.log) | a request with the intermediate installed: HTTP `200` and approval |

each file holds selected lines without times, not a continuous record. the full logs, the registration logs and the call log are not published. the results of the experiment come from those logs.

## TLS

| file | contents |
|---|---|
| [server-chain-check.txt](tls/server-chain-check.txt) | check of the server's chain, December 2026 |
| [server-leaf-certificate.txt](tls/server-leaf-certificate.txt) | server certificate details |
| [intermediate-certificate.txt](tls/intermediate-certificate.txt) | DigiCert intermediate details |

## screenshots

| file | shows |
|---|---|
| [activation-error.png](screenshots/activation-error.png) | the iOS message |
| [activation-pending.png](screenshots/activation-pending.png) | the Fizz activation page |
| [wifi-fizz-label.png](screenshots/wifi-fizz-label.png) | carrier name after activation |
| [ims-status.png](screenshots/ims-status.png) | IMS status; it does not show Wi-Fi Calling |

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

[back to the main README](../README.md)

</div>

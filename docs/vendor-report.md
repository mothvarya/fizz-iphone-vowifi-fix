<sub>[Guide and overview](../README.md) · [Repository index](repository-index.md) · [Evidence](../evidence/README.md) · **English** | [Français](fr/vendor-report.md)</sub>

# Technical report for Fizz and Videotron

**Subject:** observed TLS certificate chain misconfiguration affecting Wi-Fi Calling activation, `ses.videotron.com:443`

**Status:** prepared. No confirmation or correction is recorded here.

This report is offered in good faith to support a technical correction. It describes what we observed and does not assess how the configuration came about.

## Summary

When tested, the Videotron entitlement server certificate was in date and matched its host name. The server that answered our checks did not send the intermediate certificate that signed it. A client that cannot obtain that certificate elsewhere is unable to build a trusted chain. On the iPhone we tested, Wi-Fi Calling and RCS entitlement requests then ended before HTTP. We tested one device on one line and do not know how many customers, if any others, are affected.

| Detail | Value |
|---|---|
| Endpoint | `ses.videotron.com:443` |
| Scope | One public address for this name, checked from several networks in December 2026; individual servers not identified |
| Sent | [Leaf certificate](../evidence/tls/server-leaf-certificate.txt) only |
| Missing | `DigiCert Global G2 TLS RSA SHA256 2020 CA1` |
| iOS errors | `MissingIntermediate`, `-9807`, `NSURLErrorDomain -1202` |
| Customer message | "To allow Wi-Fi calling on this account, contact Fizz." |

## Client log

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter: <context> getEntitlement, Posting result AttemptFailed: STATUS_TEMPORARY_FAILURE
```

These lines are a de-identified and shortened excerpt. In the failed attempts, the connection ended before HTTP and EAP-AKA, so application logs may contain no entry. Records of TLS handshakes closed by the client after it receives the certificate may be more useful.

## Reproduction

```sh
openssl s_client -connect ses.videotron.com:443 -servername ses.videotron.com -showcerts </dev/null
```

At our last check, in December 2026, this showed one certificate and `Verify return code: 21 (unable to verify the first certificate)`.

## Recommended correction

We suggest confirming the current configuration first, since it may have changed. If the chain is still incomplete, each TLS endpoint of the service, including each load-balanced node, could be configured to send:

1. The server's current certificate
2. The intermediate certificate or certificates that link it to a public root

For the certificate we observed, the intermediate was `DigiCert Global G2 TLS RSA SHA256 2020 CA1`, available from [DigiCert](https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt). If the certificate or its issuer has changed, the chain supplied with the current certificate applies instead.

The root does not normally need to be sent. Nothing we observed requires a new certificate. The certificate we observed is valid until early March 2027. Including the full chain in the renewal process may help keep the correction in place.

The certificate we observed also covers `sesmr.videotron.com` and `sesqy.videotron.com`. When last checked in December 2026, both also sent only this certificate, without the intermediate.

Some clients can work around an incomplete chain. The server certificate gives a download address for its intermediate, and Apple documents that iOS [may fetch a missing intermediate](https://developer.apple.com/documentation/security/sectrustsetnetworkfetchallowed%28_:_:%29). In the failed attempts, iOS still reported `MissingIntermediate`; we do not know why no download completed. Sending the full chain removes this dependency.

## Validation

- Check each node directly, not only the shared name.
- Use a client that has no stored copy of the intermediate. [check-tls-chain.sh](../tools/check-tls-chain.sh) reports status `3` when only a local copy completes the chain.
- Confirm that the server sends its certificate and every intermediate, and that the return code is `0`. The chain we observed would have two certificates.
- Do not rely on a phone that was activated earlier: it may keep an earlier approval. Look for a new entitlement request that succeeds.
- Test activation on an iPhone without the workaround, including account setup, IMS registration, and incoming and outgoing calls.

## Evidence

Every recorded request failed without the intermediate on the phone and succeeded with it. The failure came back when the intermediate was absent again. The sample is small and exact counts are withheld ([analysis](technical-analysis.md#the-experiment)). This supports the client-side workaround on that phone. It does not exclude other contributing factors or describe the server's current state.

## Research credit

This issue was independently investigated and documented by [mothvarya](https://github.com/mothvarya). If this report helps resolve it, a mention of the original research in any related public notice would be appreciated.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

Previous: [Reproduction and tools](reproduction.md) · [Back to the main README](../README.md) · Next: [Privacy](privacy.md)

</div>

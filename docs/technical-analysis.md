<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/technical-analysis.md)</sub>

# technical analysis

## activation sequence

1. the user turns on Wi-Fi Calling.
2. `CommCenter` contacts the carrier's entitlement server. for Fizz, the carrier bundle we read names `https://ses.videotron.com`.
3. the server authenticates the SIM with EAP-AKA and returns the entitlement.
4. iOS opens an IKEv2/IPsec tunnel to the calling gateway (ePDG) and registers IMS voice through it.

in the failed attempts, the process stopped at step 2, during TLS validation. no HTTP response was received.

## the certificate chain

<picture><source media="(max-width: 640px)" srcset="../assets/en/chain-mobile.svg"><img src="../assets/en/chain.svg" width="100%" alt="the server certificate is signed by the DigiCert intermediate, which was not sent; the intermediate is signed by the DigiCert root, which is already on the iPhone"></picture>

| certificate | role | usual source |
|---|---|---|
| `ses.videotron.com` | leaf | server |
| `DigiCert Global G2 TLS RSA SHA256 2020 CA1` | intermediate | server |
| `DigiCert Global Root G2` | root | client trust store |

a trusted root is not enough by itself. the client must also obtain the intermediate that links it to the leaf. TLS 1.3 lets a server omit a trust anchor that clients are known to have ([RFC 8446, section 4.4.2](https://www.rfc-editor.org/rfc/rfc8446#section-4.4.2)). an intermediate is not normally a trust anchor. the table shows the chain we observed; other servers use other chains.

some clients can compensate for an incomplete chain by using a stored intermediate or by downloading it from the address given in the leaf certificate. as a result, the same server can be reached by one client and not by another.

## independent server check

OpenSSL, using a system trust store, in December 2026 ([output](../evidence/tls/server-chain-check.txt)):

```text
Certificates sent: 1
Verification error: 20 at 0 depth lookup: unable to get local issuer certificate
Result: issuer certificate missing (incomplete chain or untrusted issuer)
```

when we added the intermediate, with no other change, the leaf verified. the leaf was in date and matched the host name ([details](../evidence/tls/server-leaf-certificate.txt)). at the time, the name resolved to one public address, which gave the same result from each network we used. we did not identify individual servers behind that address.

## error codes

| log value | meaning |
|---|---|
| `MissingIntermediate` | the issuer of the leaf was not found |
| `-9807` | `errSSLXCertChainInvalid`: invalid certificate chain |
| `-1202` | `NSURLErrorServerCertificateUntrusted` |

Apple documents [`-9807`](https://developer.apple.com/documentation/security/errsslxcertchaininvalid) and [`-1202`](https://developer.apple.com/documentation/foundation/nsurlerrorservercertificateuntrusted-swift.var). `MissingIntermediate` is the text iOS wrote in the log; we found no public Apple documentation for it.

## why iOS says "contact Fizz"

```text
Preferences(TelephonyPreferences): Asked for requestCarrierController when provisioning status is not-allowed. Returning generic error alert controller
Preferences(CoreFoundation): Bundle: <private>, key: <private>, value: , table: TelephonyPreferences, localizationNames: (null), result: To allow Wi-Fi calling on this account, contact %@.
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
```

iOS loaded the alert before sending the request, so the text could not reflect the result of that attempt. a successful attempt loaded the same text too.

## the experiment

<picture><source media="(max-width: 640px)" srcset="../assets/en/experiment-mobile.svg"><img src="../assets/en/experiment.svg" width="100%" alt="requests failed without the intermediate and succeeded with it installed"></picture>

| condition | recorded requests | response |
|---|---|---|
| without the intermediate | all failed | `-1202` |
| with it installed | all succeeded | HTTP `200` |

each condition was tested several times. the sample is small, but the result followed the certificate: the failure came back when it was absent again. conditions on the server were outside our control. exact counts are [withheld](privacy.md); the log lines in this document are de-identified and shortened excerpts of [failed](../evidence/logs/tls-failure.log) and [successful](../evidence/logs/entitlement-success.log) requests.

## what each stage shows

| stage | observed in the logs | what it does not show |
|---|---|---|
| entitlement response | HTTP `200` and `VoWiFi Entitlement:Allowed` | that the account setup is complete |
| account provisioning | the account setup was completed | that the phone is registered |
| IMS registration | voice registered over Wi-Fi | that calls connect or carry sound |
| RCS registration | RCS registered over Wi-Fi | that messages can be sent or received |
| voice call | one outgoing call placed and answered | incoming calls, sound quality, two-way audio or long-term reliability |

## IMS and RCS registration

voice and RCS use separate registrations. iOS writes the same "IMS registration" message for both; the log category separates them, `sip.reg.ims` for voice and `sip.reg.laz` for RCS. in our test, both registered over Wi-Fi.

RCS uses the same entitlement request as Wi-Fi Calling. sending and receiving RCS messages was not tested.

without the certificate, new entitlement requests failed, but an existing activation did not stop at once. we do not know how long it would have lasted.

## call verification

one outgoing call was dialled over Wi-Fi and answered. sound quality and two-way audio were not verified. registration and call logs are [not published](privacy.md).

## confirmed and interpreted

**confirmed by logs or direct checks**

- the server that answered our checks sent one certificate.
- iOS rejected it with `MissingIntermediate`.
- recorded requests failed without the intermediate and succeeded with it. the failure came back when it was absent again.
- the failure was the same with and without a VPN.

**interpretation**

- iOS did not appear to download the missing intermediate itself. Apple documents that a trust evaluation [may fetch a missing intermediate](https://developer.apple.com/documentation/security/sectrustsetnetworkfetchallowed%28_:_:%29) and that this is on by default for TLS. the server certificate gives a download address, yet the log shows `MissingIntermediate`. we do not know whether `CommCenter` turns this off or whether a download failed.
- Wi-Fi Calling may have continued after removal because the iPhone kept an earlier approval. the logs are consistent with this, but we did not study how iOS stores it.
- other iPhones may work because they have a stored copy. this was not tested.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

previous: [certificate verification](certificate-verification.md) · [back to the main README](../README.md) · next: [investigation](investigation.md)

</div>

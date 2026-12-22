<div align="center">

<picture><source media="(max-width: 640px)" srcset="assets/en/banner-mobile.svg"><img src="assets/en/banner.svg" width="100%" alt="Wi-Fi Calling on Fizz: a missing TLS intermediate certificate"></picture>

**English** | [Français](README.fr.md)

### [i just want to fix Wi-Fi Calling](#part-i-user-guide)

### [i want to understand the technical investigation](#part-ii-technical-investigation)

</div>

# Fizz Wi-Fi Calling not working on iPhone: a missing TLS intermediate certificate

if Wi-Fi Calling will not turn on with Fizz and your iPhone says "To allow Wi-Fi calling on this account, contact Fizz", one possible cause is a missing certificate on the server that approves Wi-Fi Calling. this page explains how to check, and describes a temporary workaround for the iPhone. the lasting correction has to be made on the server.

This independent research is provided in good faith to assist affected customers and facilitate technical investigation. It is not affiliated with, endorsed by, or conducted on behalf of Fizz, Videotron, Apple, or DigiCert.

<picture><source media="(max-width: 640px)" srcset="assets/en/part-1-mobile.svg"><img src="assets/en/part-1.svg" width="100%" alt="part I: user guide"></picture>

## part I: user guide

[the error](#the-error) · [what is happening](#what-is-happening) · [does this apply to you?](#does-this-apply-to-you) · [already fixed?](#has-it-already-been-fixed) · [safety](#is-the-certificate-safe) · [install](#install-the-certificate) · [turn on](#turn-on-wi-fi-calling-and-check-it) · [remove](#remove-the-certificate) · [still not working](#if-it-did-not-help) · [questions](#common-questions)

you do not need a computer for these steps.

### the error

when you turn on Wi-Fi Calling, the iPhone shows:

```text
To allow Wi-Fi calling on this account, contact Fizz.
```

<p align="center"><img src="evidence/screenshots/activation-error.png" width="320" alt="iPhone Wi-Fi Calling screen with the message: To allow Wi-Fi calling on this account, contact Fizz"></p>

### what is happening

before it turns on Wi-Fi Calling, your iPhone asks a server for permission. for Fizz, a Videotron brand, that server is `ses.videotron.com`. to set up a secure connection, the iPhone needs two certificates that lead to one it already knows. when we tested it, the server sent only the first one.

the iPhone then ended the connection, as it is designed to do, and received no answer to its request. the message mentions the account. in our case, however, the server returned a successful authorization (entitlement) response once the missing certificate was available on the iPhone.

this describes the setup we studied. it does not mean that other lines, other phones or other secure connections have the same problem.

### does this apply to you?

this guide may help if **all** of these are true:

- your line is with Fizz and mobile service works.
- you see the exact message above when you turn on Wi-Fi Calling.
- you turned Wi-Fi Calling off and on once, and the message came back.

> [!IMPORTANT]
> the same message can have other causes, such as an unsupported phone or a line that is not ready for Wi-Fi Calling. do not install the certificate just because you see the message. first check whether the server still sends an incomplete chain.

the message on screen does not give the reason. a server check, described in the next section, shows what the server sends. the iPhone's [system log](docs/reproduction.md#iphone-log) can show what happened on your own phone, but reading it requires a computer.

### has it already been fixed?

1. turn on Wi-Fi Calling again. if it works, you may not need this guide. this does not show that the server was corrected, because an iPhone that was activated before may keep working for a while.
2. in your browser, use a public TLS checker such as [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) and enter `ses.videotron.com`. a result such as "Chain issues: Incomplete" means that the server it reached did not send the full chain at that time. we did not use this service in our own tests.
3. if you have a computer, run [our check](docs/reproduction.md#server-check).

when we last checked, in December 2026, the one public address behind this name sent an incomplete chain. that may have changed. a single good result does not show that every server has been updated, because several can share the same name.

### is the certificate safe?

installing a certificate by hand always calls for care, and we cannot guarantee that it is free of risk. this certificate is published by DigiCert, a public certificate authority. its role is to link a server's certificate to a DigiCert root certificate that iOS already includes. it is not a new root certificate. we tested it on one iPhone and did not study every possible effect.

normally, a server sends this certificate each time a device connects, and the device does not need its own copy. installing it by hand is different: a copy stays on your iPhone until you remove it. it can help only that iPhone, and it changes nothing on the server. this is a temporary workaround, not a permanent correction.

if you decide to install it, take these precautions:

- download it only from DigiCert's own address, given below. check that the address begins with `https://cacerts.digicert.com/`.
- never install a certificate sent to you by someone else for this problem.
- **do not** turn on full trust for it in Certificate Trust Settings. that is not needed.
- do not install anything if the name is different from the one below.

> [!NOTE]
> checking the name on an iPhone is useful, but it is not proof. names can be copied. downloading directly from DigiCert over HTTPS is an important protection. for a stronger check, use a computer to [compare the certificate's fingerprint](docs/certificate-verification.md).

### install the certificate

<table>
<tr>
<td width="72" align="center"><img src="assets/icons/download.svg" width="40" alt="download"></td>
<td><b>1. download the file</b><br>on your iPhone, open this official DigiCert link:<br><a href="https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt">DigiCert Global G2 TLS RSA SHA256 2020 CA1</a><br>in Chrome, tap <b>Save…</b> at the bottom of the screen.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/search.svg" width="40" alt="open the file"></td>
<td><b>2. open the file</b><br>when the download ends, tap <b>OPEN IN…</b>, then <b>Open in Downloads</b>. in the Files app, tap the file that ends in <code>.crt</code>. iOS shows <b>Profile Downloaded</b>. tap <b>Close</b>. nothing is installed yet.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/phone.svg" width="40" alt="iPhone settings"></td>
<td><b>3. open the profile</b><br>open <b>Settings</b> and tap <b>Profile Downloaded</b>. if you do not see it, go to <b>Settings &gt; General &gt; VPN &amp; Device Management</b> and tap the DigiCert profile.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/shield.svg" width="40" alt="check"></td>
<td><b>4. check the name</b><br>it must be exactly <code>DigiCert Global G2 TLS RSA SHA256 2020 CA1</code>. if the details show an issuer, it should be <code>DigiCert Global Root G2</code>. if anything is different, stop and remove the profile.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/check.svg" width="40" alt="install"></td>
<td><b>5. install</b><br>tap <b>Install</b> in the top right corner, enter your passcode if asked, and confirm. this is an intermediate certificate, so you do not need to turn on full trust.</td>
</tr>
</table>

these steps describe Chrome on an iPhone set to English. in Safari and in other iOS versions, the buttons can differ. we do not have screenshots of these installation screens.

### turn on Wi-Fi Calling and check it

<table>
<tr>
<td width="72" align="center"><img src="assets/icons/toggle.svg" width="40" alt="switch"></td>
<td><b>1. turn it on</b><br>connect to Wi-Fi. open <b>Settings &gt; Cellular</b>, choose your Fizz line if you have more than one, then open <b>Wi-Fi Calling</b>. on some versions it is under <b>Settings &gt; Apps &gt; Phone</b>. the old message may appear one last time. wait a minute, then try once more.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/phone.svg" width="40" alt="activation page"></td>
<td><b>2. follow the Fizz page</b><br>if a page says activation is pending, wait up to five minutes, then turn on Wi-Fi Calling again. if you are asked for an emergency address, enter your real one.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/check.svg" width="40" alt="result"></td>
<td><b>3. check the result</b><br>open Control Centre. the carrier name should become <b>WiFi Fizz</b>. this indicates that the iPhone is registered for Wi-Fi Calling. to check that calls work, make a short call and have someone call you back.</td>
</tr>
</table>

| Fizz activation page | carrier name after activation |
|:---:|:---:|
| <img src="evidence/screenshots/activation-pending.png" width="260" alt="Fizz page: Wi-Fi calling is pending activation. Activation may take up to 5 minutes."> | <img src="evidence/screenshots/wifi-fizz-label.png" width="260" alt="carrier name in Control Centre: WiFi Fizz"> |

avoid trying many times in a row. iOS can limit repeated activation requests.

### remove the certificate

we suggest keeping the certificate until the server sends a complete chain. in our test, permission requests failed again after it was removed. when a [new check](#has-it-already-been-fixed) shows a complete chain, you should no longer need it.

to remove it, go to **Settings > General > VPN & Device Management**, tap the DigiCert certificate, then remove it and confirm. use Wi-Fi Calling for a few days afterwards. if it stops working, check the server again.

### if it did not help

1. remove the certificate if it changed nothing.
2. restart the iPhone and try Wi-Fi Calling once more on another Wi-Fi network, without a VPN.
3. contact Fizz. say that Wi-Fi Calling activation fails, and share this text:

```text
Wi-Fi Calling activation fails on iPhone.
Please check whether the entitlement server
ses.videotron.com:443 sends its full TLS
certificate chain, with every intermediate
certificate. In an independent test in
December 2026, "DigiCert Global G2 TLS RSA
SHA256 2020 CA1" was not sent. When it is
missing, iOS can report MissingIntermediate
and NSURLErrorDomain -1202.
```

> [!CAUTION]
> Do not rely on this guide for emergency calling. We did not test 911 calls over Wi-Fi, before or after the workaround.

### common questions

**does this change how my iPhone checks other websites?** it may help the iPhone complete the chain for other sites that use the same DigiCert certificate. it is not meant to make the iPhone accept sites it does not trust. we did not test other effects.

**do I need to delete my eSIM?** deleting it would not add the missing certificate, so we do not recommend it for this problem.

**does this work on every iPhone?** we tested one iPhone. we cannot promise the same result on yours.

more answers: [frequently asked questions](docs/faq.md).

<p align="center"><img src="assets/divider.svg" alt=""></p>

<picture><source media="(max-width: 640px)" srcset="assets/en/part-2-mobile.svg"><img src="assets/en/part-2.svg" width="100%" alt="part II: technical investigation"></picture>

## part II: technical investigation

[executive summary](#executive-summary) · [method](#investigation-methodology) · [chain](#tls-certificate-chain-analysis) · [experiment](#controlled-experiment) · [CommCenter](#commcenter-evidence) · [IMS and RCS](#ims-and-rcs-registration) · [call](#call-verification) · [tools](#diagnostic-tools) · [correction](#recommended-server-side-correction) · [limitations](#research-limitations) · [disclosure](#disclosure-status) · [credit](#research-credit) · [index](#complete-repository-index)

### executive summary

in December 2026, `ses.videotron.com:443`, the entitlement server named in Apple's carrier settings for Fizz, sent its leaf certificate without the intermediate `DigiCert Global G2 TLS RSA SHA256 2020 CA1`. the iPhone we tested ended the connection with `MissingIntermediate` and `NSURLErrorDomain -1202`. its entitlement requests received no response, and Wi-Fi Calling (VoWiFi) activation did not complete.

| finding | result |
|---|---|
| certificates sent by the address tested | 1, the leaf only |
| entitlement requests without the intermediate on the phone | all recorded requests failed |
| with it installed | all recorded requests succeeded, HTTP `200` |
| same failure with and without a VPN | yes |
| outgoing call over Wi-Fi | 1 placed and answered |

an approved entitlement request, a completed account setup, IMS registration, RCS registration and a working voice call are separate stages. [what each result shows](docs/technical-analysis.md#what-each-stage-shows).

### investigation methodology

1. read Apple's carrier bundle for Fizz to find the entitlement server and the calling gateway.
2. record the iPhone's system log during activation.
3. examine hypotheses: account provisioning, VPN and routing, server availability.
4. check the server's certificate chain independently with OpenSSL.
5. change one thing, the intermediate certificate, and compare the results with and without it.

times, exact counts and the sequence of events are withheld to protect privacy. see [privacy and data handling](docs/privacy.md). method: [investigation](docs/investigation.md).

### TLS certificate chain analysis

<picture><source media="(max-width: 640px)" srcset="assets/en/chain-mobile.svg"><img src="assets/en/chain.svg" width="100%" alt="certificate chain: the server certificate is signed by the DigiCert intermediate, which was not sent; the intermediate is signed by the DigiCert root, which is already on the iPhone"></picture>

the root certificate on the iPhone did not sign the server's certificate directly. an intermediate did. without it, a client that cannot obtain the intermediate elsewhere has no way to link the two. this is the chain we observed on this server. other TLS servers use other chains, sometimes with several intermediates.

<picture><source media="(max-width: 640px)" srcset="assets/en/flow-failure-mobile.svg"><img src="assets/en/flow-failure.svg" width="100%" alt="before: iPhone, entitlement server, TLS validation, missing link, not activated"></picture>

<picture><source media="(max-width: 640px)" srcset="assets/en/flow-fixed-mobile.svg"><img src="assets/en/flow-fixed.svg" width="100%" alt="with the intermediate installed: iPhone, entitlement server, TLS validation, link found, activated"></picture>

details and error codes: [technical analysis](docs/technical-analysis.md). server output: [chain check](evidence/tls/server-chain-check.txt), [leaf](evidence/tls/server-leaf-certificate.txt), [intermediate](evidence/tls/intermediate-certificate.txt).

### controlled experiment

<picture><source media="(max-width: 640px)" srcset="assets/en/experiment-mobile.svg"><img src="assets/en/experiment.svg" width="100%" alt="requests failed without the intermediate and succeeded with it installed"></picture>

| condition | recorded requests | response |
|---|---|---|
| without the intermediate | all failed | `-1202` |
| with it installed | all succeeded | HTTP `200` |

we compared the two conditions several times, but the sample is small. the failure came back when the certificate was absent again. the certificate was the only thing we deliberately changed. conditions on the server were outside our control. the results come from logs that are not published, so this repository alone cannot confirm them. shortened excerpts: [failure](evidence/logs/tls-failure.log), [success](evidence/logs/entitlement-success.log).

### CommCenter evidence

`CommCenter` is the iOS process that handles carrier services.

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter(CFNetwork): Connection <n>: TLS Trust result -9807
CommCenter: <context> Response Status: '<private>', Result: 0 (<private>), Status: '-1' (<private>), ErrorCode: '-1202' (<private>)
```

with the intermediate installed:

```text
CommCenter(CFNetwork): Connection <n>: TLS Trust result 0
CommCenter: <context> Response Status: '<private>', Result: 1 (<private>), Status: '200' (<private>), ErrorCode: '0' (<private>)
CommCenter: <context> VoWiFi Entitlement:Allowed
```

`-9807` means an invalid certificate chain. `-1202` means that the server certificate is not trusted. the visible "contact Fizz" text is a [generic iOS alert](docs/technical-analysis.md#why-ios-says-contact-fizz).

### IMS and RCS registration

the line had [IMS voice and SMS](evidence/screenshots/ims-status.png) over LTE. with Wi-Fi Calling active, IMS voice and RCS both registered over Wi-Fi. registration alone does not show that calls or messages work. registration logs are not published. see the [analysis](docs/technical-analysis.md#ims-and-rcs-registration).

### call verification

one outgoing call was placed over Wi-Fi and answered. this is only a partial check of voice service. neither sound quality nor two-way audio was verified. the call log is not published.

### diagnostic tools

| tool | purpose | run |
|---|---|---|
| [check-tls-chain.sh](tools/check-tls-chain.sh) | does the server itself send a complete chain? | `tools/check-tls-chain.sh` |
| [verify-intermediate.sh](tools/verify-intermediate.sh) | is the bundled certificate genuine? | `tools/verify-intermediate.sh` |
| [filter-ios-log.py](tools/filter-ios-log.py) | extract and mask activation events | `tools/filter-ios-log.py --no-times capture.txt` |
| [ike-probe.py](tools/ike-probe.py) | does the calling gateway give a valid first reply? | `tools/ike-probe.py` |

a successful check describes only the server that answered. a computer may already have the intermediate, and several servers may share one name. `check-tls-chain.sh` detects the first case. for the second, repeat it or test each server directly. [usage and exit codes](docs/reproduction.md).

### recommended server-side correction

we suggest configuring each TLS endpoint of the service to send its current leaf certificate followed by the intermediate certificate or certificates that link it to a public root. for the leaf we observed, that was `DigiCert Global G2 TLS RSA SHA256 2020 CA1`. if the certificate or its issuer has changed since then, the matching chain applies instead. the [technical report](docs/vendor-report.md) covers reproduction, correction and validation.

### research limitations

- one iPhone, one line and one version of iOS. the number of affected customers is unknown.
- one public server address, checked from several networks in December 2026. individual servers behind it were not identified.
- not tested: incoming calls, SMS, call quality, airplane mode, use outside Canada, emergency calls, Android.
- how long Wi-Fi Calling continues to work while entitlement requests fail is unknown.
- logs are published only as shortened, de-identified excerpts. see [what was changed](docs/privacy.md).

### disclosure status

this research describes an observed TLS certificate chain misconfiguration affecting Wi-Fi Calling activation. it is not a report of a security vulnerability. a [report for the operator](docs/vendor-report.md) is prepared to support a technical correction. this repository records no reply, confirmation or correction.

### research credit

this issue was independently investigated and documented by [mothvarya](https://github.com/mothvarya). if this research helps resolve it, a mention of the original work in any related public notice would be appreciated.

### complete repository index

| document | subject |
|---|---|
| [FAQ](docs/faq.md) | short answers |
| [certificate verification](docs/certificate-verification.md) | fingerprint and cryptographic checks |
| [technical analysis](docs/technical-analysis.md) | cause, codes, experiment, registration, call |
| [investigation](docs/investigation.md) | method, hypotheses and corrections |
| [reproduction and tools](docs/reproduction.md) | commands, exit codes, tests |
| [technical report](docs/vendor-report.md) | server-side correction |
| [privacy](docs/privacy.md) | what was changed in the evidence |
| [evidence guide](evidence/README.md) | sources and masking |
| [every file](docs/repository-index.md) | full index |

Original code is under the [MIT License](LICENSE). Original text and drawings, copyright 2026 mothvarya, are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may share and adapt them if you credit mothvarya, link to the license and indicate changes. The DigiCert certificate, screenshots of iOS and Fizz pages, iOS log messages and trademarks belong to their owners. Questions about safety or personal data: [SECURITY.md](SECURITY.md).

<div align="center">

**English** | [Français](README.fr.md)

</div>

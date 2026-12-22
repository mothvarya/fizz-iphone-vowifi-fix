<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/investigation.md)</sub>

# investigation

this page describes the method, not a timeline. times and the sequence of individual events are withheld. log lines are de-identified and shortened, and commands are shown in a cleaned, equivalent form. [why](privacy.md).

## 1. symptom

mobile service worked on a Fizz line. turning on Wi-Fi Calling produced this message:

```text
To allow Wi-Fi calling on this account, contact Fizz.
```

## 2. carrier settings

Apple ships operator settings in carrier bundles. we read the Fizz bundle, `Videotron_Fizz_ca`, with a bundle parser.

| setting | value |
|---|---|
| Wi-Fi Calling name | `WiFi Fizz` |
| entitlement server | `https://ses.videotron.com` |
| calling gateway (ePDG) | `epdg.epc.mnc500.mcc302.pub.3gppnetwork.org` |
| `EnableWiFiCallingWithoutEntitlement` | `false` |

these settings include Wi-Fi Calling for Fizz and indicate that activation depends on the entitlement server.

## 3. IMS status

the iPhone showed [IMS voice and SMS](../evidence/screenshots/ims-status.png) over LTE. this made a general service problem less likely. it does not show that Wi-Fi Calling worked.

## 4. system log

the iPhone was connected to a Linux computer with libimobiledevice:

```sh
idevicepair validate
idevicesyslog --no-colors > capture.txt
```

the first command checks that the devices are paired. the second records the system log. `CommCenter` named the server:

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
```

## 5. hypotheses

| hypothesis | observation | outcome |
|---|---|---|
| the line was not enabled for Wi-Fi Calling | the server returned a successful entitlement response once TLS succeeded; the account setup was then completed | not the direct cause of the TLS failure; not excluded as a contributing factor |
| VPN or routing | same error with and without a VPN | not the direct cause |
| server unavailable | the server answered from every network we used | not supported |

## 6. corrections made during the work

**the server check.** an early `openssl` test already reported `unable to verify the first certificate`. we first recorded only that the server was reachable. that step also used `curl -k`, which ignores certificate errors. the [tools in this repository](reproduction.md) keep certificate checks on.

**a working phone.** Wi-Fi Calling did not stop at once without the certificate, which first suggested that it was no longer needed. the logs showed that new requests were failing.

## 7. the TLS failure

```text
trustd: cert[0]: MissingIntermediate =(leaf)[force]> 0
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter(CFNetwork): Task <uuid>.<n> HTTP load failed, 0/0 bytes (error code: -1202 [3:-9807])
```

we then counted the certificates sent by the server and tested the leaf with the published intermediate:

```sh
openssl s_client -connect ses.videotron.com:443 -servername ses.videotron.com -showcerts </dev/null
openssl verify -untrusted intermediate.pem leaf.pem
```

the server sent one certificate. with the intermediate, the leaf verified.

## 8. the experiment

we compared two conditions several times: without the intermediate and with it installed. every recorded request failed without it and succeeded with it. the failure came back when it was absent again. nothing else was deliberately changed. with the certificate installed, Fizz showed an [activation page](../evidence/screenshots/activation-pending.png) and Wi-Fi Calling could be turned on. see the [analysis](technical-analysis.md#the-experiment).

## 9. log archive

the phone's stored logs were also exported and decoded with [macos-UnifiedLogs](https://github.com/mandiant/macos-UnifiedLogs):

```sh
idevicesyslog archive logs.tar
unifiedlog_iterator --mode log-archive --input logs --format jsonl --output decoded.jsonl
```

a live capture can drop lines, so the stored logs were used to complete the record. neither source is published in full.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

previous: [technical analysis](technical-analysis.md) · [back to the main README](../README.md) · next: [reproduction and tools](reproduction.md)

</div>

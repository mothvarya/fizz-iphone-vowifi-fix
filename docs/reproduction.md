<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/reproduction.md)</sub>

# reproduction and tools

checking the server requires a computer, but not an iPhone or a Fizz account.

## tools

| tool | purpose | requires |
|---|---|---|
| [check-tls-chain.sh](../tools/check-tls-chain.sh) `[host] [port]` | does the server itself send a complete chain? | OpenSSL 1.1.1+ |
| [verify-intermediate.sh](../tools/verify-intermediate.sh) `[--offline]` | is the bundled certificate genuine, and does it complete the chain? | OpenSSL 1.1.1+ |
| [filter-ios-log.py](../tools/filter-ios-log.py) `[--no-times] capture.txt` | extract activation events and mask common identifiers | Python 3.8+ |
| [ike-probe.py](../tools/ike-probe.py) `[address ...]` | does the ePDG give a valid first IKE reply? | Python 3.8+ |

the tools keep certificate verification on. the two shell tools stop after 15 seconds; set `TIMEOUT` to change this. `ike-probe.py` has its own short limits. every tool explains its use with `--help`.

## server check

```sh
tools/check-tls-chain.sh
```

| exit status | meaning |
|---|---|
| `0` | the certificates sent by the server link its leaf to a trusted root |
| `1` | verification failed |
| `2` | the test could not run, or an argument was not valid |
| `3` | verification passed only because this computer already has an intermediate that the server did not send |

> [!IMPORTANT]
> status `0` describes the server that answered. several servers can share one name, so repeat the check, if possible from different networks. an ordinary successful TLS connection is weaker evidence, because the computer may already have the intermediate.

## iPhone log

with libimobiledevice, unlock the iPhone, accept the trust prompt, and record while you turn on Wi-Fi Calling:

```sh
idevicepair validate
idevicesyslog --no-colors > capture.txt
tools/filter-ios-log.py --no-times capture.txt > events.txt
```

`MissingIntermediate` followed by `-1202` matches the failure described here. the live capture can drop lines, so a missing message does not prove that an event did not happen.

> [!CAUTION]
> raw captures contain phone numbers, network names and other private data. the filter masks common formats, but it cannot recognize names or every identifier. exact times can also help an operator identify you. read every line before sharing anything.

## gateway check

```sh
tools/ike-probe.py
```

the tool sends the first IKE message with the settings from the Fizz carrier bundle, then checks the header, payloads and selected algorithms of the reply. the first exchange is not authenticated, so a valid reply does not prove who answered. it does not test the SIM, entitlement or calls.

## tests

```sh
tests/run.sh
```

[run.sh](../tests/run.sh) works offline. it covers chains with no, one or several intermediates, with and without the root, a stored intermediate that completes the chain locally, unreadable OpenSSL output, invalid arguments, time limits, endless replies, interruption and the published fingerprint. it also runs [test_ike_probe.py](../tests/test_ike_probe.py), [test_filter.py](../tests/test_filter.py) and [test_docs.py](../tests/test_docs.py).

the shell tools were run on Linux with bash in POSIX mode, with dash and with BusyBox utilities. they were written to avoid GNU-only options, but we did not run them on macOS or BSD. macOS supplies LibreSSL instead of OpenSSL, which we did not test either. if a tool reports status `2` there, install OpenSSL 1.1.1 or later.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

previous: [investigation](investigation.md) · [back to the main README](../README.md) · next: [technical report](vendor-report.md)

</div>

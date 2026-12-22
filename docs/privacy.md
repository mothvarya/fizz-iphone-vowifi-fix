<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/privacy.md)</sub>

# privacy and data handling

the evidence was reduced to protect the person whose phone was studied. the published log lines are de-identified, shortened excerpts. the results and the wording of the messages were kept.

## what was changed

| data | change |
|---|---|
| times and intervals | removed, both absolute and relative |
| sequence of events | reduced to a comparison of two conditions |
| individual requests and exact counts | withheld; results described in words |
| registration and call logs | not published |
| device and iOS version | described in general terms |
| phone numbers, SIM and device identifiers, call and session identifiers | removed |
| connection, process and context numbers | removed or replaced |
| network addresses and interfaces | removed from logs |
| screenshots | cropped to remove unrelated details; metadata removed |

## what this means for the evidence

the excerpts show the messages, not a complete record. they do not prove the number or the order of requests. those results come from logs that are not published, so readers cannot confirm them from this repository alone. the server check can be repeated by anyone.

`<private>` was written by iOS. `<n>`, `<context>` and `<uuid>` are ours.

## limits of de-identification

removing details lowers the risk of identification but does not eliminate it. an operator has its own server, account and call records. the topic, the described results and the publication date may still be enough to suggest a line. this evidence should not be considered anonymous.

if you share your own logs, remove times as well as identifiers. `tools/filter-ios-log.py --no-times` can help, but read the result yourself.

if you find personal data here, follow [SECURITY.md](../SECURITY.md).

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

previous: [technical report](vendor-report.md) · [back to the main README](../README.md) · next: [FAQ](faq.md)

</div>

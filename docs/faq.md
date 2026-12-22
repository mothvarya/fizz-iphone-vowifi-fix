<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/faq.md)</sub>

# frequently asked questions

## why does my iPhone say "To allow Wi-Fi calling on this account, contact Fizz"?

in our logs, iOS showed this message when it held no approval for Wi-Fi Calling on the line. the message does not say why. in this case, the iPhone could not set up a secure connection to `ses.videotron.com`, so it received no answer.

## is this why Fizz Wi-Fi Calling is not working on my iPhone?

it may be. follow [does this apply to you?](../README.md#does-this-apply-to-you) first. a [server check](reproduction.md#server-check) shows what the server sends. with a computer, the [iPhone log](reproduction.md#iphone-log) can show what happened on your phone: look for `MissingIntermediate` followed by `-1202`. a different error suggests a different problem.

## Fizz Wi-Fi Calling activation failed. should I install the certificate right away?

no. check first whether Wi-Fi Calling works now and whether the server still sends an incomplete chain. the workaround addresses only this specific certificate problem.

## is it safe to install the certificate?

we cannot give an absolute guarantee. it is a public DigiCert intermediate certificate signed by a root that iOS already trusts, and we tested it on one iPhone. if you install it, download it only from DigiCert, check the name, and do not turn on full trust. [read the precautions](../README.md#is-the-certificate-safe).

## can I check that the certificate is genuine on my iPhone?

only partly. you can check the web address, the certificate name and the issuer. a full check compares the [SHA-256 fingerprint](certificate-verification.md) on a computer.

## do I need a computer?

not to install the certificate or turn on Wi-Fi Calling. you need one to compare the fingerprint, read the iPhone's log or run the scripts in this repository.

## will reinstalling the eSIM or resetting network settings help?

neither adds the missing certificate, so we do not expect them to resolve this particular error. we did not test them. do not delete an eSIM unless you know how to get it back.

## can I remove the certificate after activation?

we suggest keeping it until the server sends a complete chain. without it, [the new requests we recorded failed](technical-analysis.md#the-experiment). Wi-Fi Calling did not stop at once in our test, but we do not know how long that lasts.

## does a VPN cause this error?

not in our case. the [error](../evidence/logs/tls-failure.log) was the same with and without one.

## what is ses.videotron.com?

it is the entitlement server in Apple's settings for Fizz. the iPhone asks it whether a line may use Wi-Fi Calling and RCS.

## what does NSURLErrorDomain -1202 mean?

it is Apple's code for a server certificate that is not trusted. here, the server's certificate was in date and matched its name, but the certificate linking it to a trusted root was missing.

## why does Wi-Fi Calling work on some other iPhones?

we do not know. one possible explanation is that those phones already have a copy of the intermediate certificate. we did not test this.

## does this affect Android?

we did not test Android.

## do calls work after the workaround?

in our test, one outgoing call over Wi-Fi was placed and answered. that is only a partial check of voice service. sound quality, two-way audio, incoming calls, SMS, emergency calls and use outside Canada were not tested.

## has the server been fixed?

this repository records no correction. when we last checked, in December 2026, the one public address we reached sent an incomplete chain. that may have changed. Wi-Fi Calling working on one phone does not show that the server was corrected. see [has it already been fixed?](../README.md#has-it-already-been-fixed) for current checks.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

previous: [privacy](privacy.md) · [back to the main README](../README.md)

</div>

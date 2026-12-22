<sub>[guide and overview](../README.md) · [repository index](repository-index.md) · [evidence](../evidence/README.md) · **English** | [Français](fr/certificate-verification.md)</sub>

# certificate verification

this page is for readers with a computer. the installation steps are in the [user guide](../README.md#install-the-certificate).

## the certificate

| detail | value |
|---|---|
| name | `DigiCert Global G2 TLS RSA SHA256 2020 CA1` |
| issuer | `DigiCert Global Root G2` |
| serial number | `0CF5BD062B5602F47AB8502C23CCF066` |
| valid | March 30, 2021 to March 29, 2031 |
| official source | <https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt> |
| copy in this repository | [DER file](../certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt) |

SHA-256 fingerprint:

```text
C8:02:5F:9F:C6:5F:DF:C9:5B:3C:A8:CC:78:67:B9:A5:87:B5:27:79:73:95:79:17:46:3F:C8:13:D0:B6:25:A9
```

## compare the fingerprint

```sh
curl -fO https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt
openssl x509 -inform DER -in DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt -noout -subject -issuer -fingerprint -sha256
```

`sha256sum` on the file gives the same value without colons. do not add `-ext` to the `openssl` command: one recent OpenSSL version printed a wrong fingerprint with that option. if the two values differ, rely on `sha256sum`.

## check the signature

```sh
tools/verify-intermediate.sh
```

[the script](../tools/verify-intermediate.sh) checks the fingerprint, confirms that the certificate leads to a root your computer already trusts, and confirms that it completes the server's chain. the signature that leads to that root is the strongest of these checks. a fingerprint published here is only as reliable as this page.

## what an iPhone can show

on an iPhone you can compare the web address, name, issuer and expiry date. these checks can reveal a mistake, but they are not cryptographic proof of authenticity. when iOS uses the certificate, it checks the signature chain itself. it does not need full trust for that.

> [!WARNING]
> do not turn on this certificate under Settings > General > About > Certificate Trust Settings. that switch is for root certificates.

## in our test

iOS logged the installed profile under an identifier made of the certificate's SHA-256 followed by the letter `a`. that log line is not published. it links the file above to the one used in the experiment.

## limits

verification shows where the certificate comes from. it does not guarantee that installing it has no other effect on your iPhone, which we did not study. the certificate matched the chain we observed in December 2026. if the server's certificate has changed since then, a different intermediate may apply.

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

[back to the main README](../README.md) · next: [technical analysis](technical-analysis.md)

</div>

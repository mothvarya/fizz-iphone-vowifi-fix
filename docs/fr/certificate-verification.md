<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../certificate-verification.md) | **Français**</sub>

# vérification du certificat

cette page s’adresse aux personnes qui ont un ordinateur. les étapes d’installation se trouvent dans le [guide d’utilisation](../../README.fr.md#installer-le-certificat).

## le certificat

| élément | valeur |
|---|---|
| nom | `DigiCert Global G2 TLS RSA SHA256 2020 CA1` |
| émetteur | `DigiCert Global Root G2` |
| numéro de série | `0CF5BD062B5602F47AB8502C23CCF066` |
| validité | du 30 mars 2021 au 29 mars 2031 |
| source officielle | <https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt> |
| copie dans ce dépôt | [fichier DER](../../certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt) |

empreinte SHA-256 :

```text
C8:02:5F:9F:C6:5F:DF:C9:5B:3C:A8:CC:78:67:B9:A5:87:B5:27:79:73:95:79:17:46:3F:C8:13:D0:B6:25:A9
```

## comparer l’empreinte

```sh
curl -fO https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt
openssl x509 -inform DER -in DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt -noout -subject -issuer -fingerprint -sha256
```

la commande `sha256sum` donne la même valeur, sans les deux-points. n’ajoutez pas `-ext` à la commande `openssl` : une version récente d’OpenSSL affichait une empreinte erronée avec cette option. si les deux valeurs diffèrent, fiez-vous à `sha256sum`.

## vérifier la signature

```sh
tools/verify-intermediate.sh
```

[le script](../../tools/verify-intermediate.sh) vérifie l’empreinte, confirme que le certificat mène à une racine que votre ordinateur reconnaît déjà et confirme qu’il complète la chaîne du serveur. la signature qui mène à cette racine est la plus solide de ces vérifications. une empreinte publiée ici n’est pas plus fiable que la page elle-même.

## ce qu’un iPhone peut montrer

sur un iPhone, vous pouvez comparer l’adresse Web, le nom, l’émetteur et la date d’expiration. ces vérifications peuvent révéler une erreur, mais elles ne constituent pas une preuve cryptographique d’authenticité. quand iOS utilise le certificat, il vérifie lui-même la chaîne de signatures. la confiance totale n’est pas nécessaire pour cela.

> [!WARNING]
> n’activez pas ce certificat dans Réglages > Général > Informations > Réglages de confiance des certificats. cette option est destinée aux certificats racines.

## dans notre test

iOS a consigné le profil installé sous un identifiant formé de l’empreinte SHA-256 du certificat, suivie de la lettre `a`. cette ligne de journal n’est pas publiée. elle relie le fichier ci-dessus à celui utilisé pendant l’expérience.

## limites

la vérification montre d’où vient le certificat. elle ne garantit pas que son installation n’a aucun autre effet sur votre iPhone, ce que nous n’avons pas étudié. le certificat correspondait à la chaîne observée en décembre 2026. si le certificat du serveur a changé depuis, un autre certificat intermédiaire peut s’appliquer.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

[retour au README](../../README.fr.md) · suivant : [analyse technique](technical-analysis.md)

</div>

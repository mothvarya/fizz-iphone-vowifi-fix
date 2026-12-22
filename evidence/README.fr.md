<sub>[guide et aperçu](../README.fr.md) · [index du dépôt](../docs/fr/repository-index.md) · [preuves](README.fr.md) · [English](README.md) | **Français**</sub>

# preuves

ces fichiers appuient les constats de l’[analyse technique](../docs/fr/technical-analysis.md). ils décrivent un seul iPhone et une seule adresse de serveur. les journaux sont abrégés et dépersonnalisés. [ce qui a été modifié](../docs/fr/privacy.md).

## journaux

| fichier | contenu |
|---|---|
| [tls-failure.log](logs/tls-failure.log) | une requête sans le certificat intermédiaire : `MissingIntermediate`, `-9807` et `-1202` |
| [entitlement-success.log](logs/entitlement-success.log) | une requête avec le certificat installé : HTTP `200` et autorisation |

chaque fichier contient des lignes choisies, sans heures, et non un relevé continu. les journaux complets, les journaux d’enregistrement et celui de l’appel ne sont pas publiés. les résultats de l’expérience en proviennent.

## TLS

| fichier | contenu |
|---|---|
| [server-chain-check.txt](tls/server-chain-check.txt) | vérification de la chaîne du serveur, décembre 2026 |
| [server-leaf-certificate.txt](tls/server-leaf-certificate.txt) | détails du certificat du serveur |
| [intermediate-certificate.txt](tls/intermediate-certificate.txt) | détails du certificat intermédiaire DigiCert |

## captures d’écran

| fichier | contenu |
|---|---|
| [activation-error.png](screenshots/activation-error.png) | le message d’iOS |
| [activation-pending.png](screenshots/activation-pending.png) | la page d’activation de Fizz |
| [wifi-fizz-label.png](screenshots/wifi-fizz-label.png) | nom du fournisseur après l’activation |
| [ims-status.png](screenshots/ims-status.png) | état IMS; il ne montre pas les appels Wi-Fi |

<p align="center"><img src="../assets/divider.svg" alt=""></p>

<div align="center">

[retour au README](../README.fr.md)

</div>

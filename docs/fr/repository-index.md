<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../repository-index.md) | **Français**</sub>

# index du dépôt

tous les fichiers du dépôt et leur utilité.

## pour commencer

| fichier | utilité |
|---|---|
| [README.md](../../README.md) | guide et enquête technique, en anglais |
| [README.fr.md](../../README.fr.md) | guide et enquête technique, en français |
| [llms.txt](../../llms.txt) | index compact pour les outils d’IA |
| [SECURITY.md](../../SECURITY.md) | utilisation prudente des certificats et des journaux, et signalement de renseignements personnels |
| [LICENSE](../../LICENSE) | licence MIT pour le code d’origine; textes et illustrations sous CC BY 4.0 |
| [.gitignore](../../.gitignore) | garde les journaux bruts et les fichiers de compilation locaux hors du dépôt |

## documents en anglais

| fichier | utilité |
|---|---|
| [docs/faq.md](../../docs/faq.md) | réponses courtes |
| [docs/certificate-verification.md](../../docs/certificate-verification.md) | vérification de l’empreinte et de la signature |
| [docs/technical-analysis.md](../../docs/technical-analysis.md) | cause, codes d’erreur, expérience, enregistrement et appel |
| [docs/investigation.md](../../docs/investigation.md) | méthode, hypothèses et corrections |
| [docs/reproduction.md](../../docs/reproduction.md) | outils, codes de sortie et tests |
| [docs/vendor-report.md](../../docs/vendor-report.md) | rapport pour les équipes techniques de Fizz et de Vidéotron |
| [docs/privacy.md](../../docs/privacy.md) | ce qui a été modifié dans les preuves |
| [docs/repository-index.md](../../docs/repository-index.md) | index des fichiers en anglais |

## documents en français

| fichier | utilité |
|---|---|
| [docs/fr/faq.md](../../docs/fr/faq.md) | réponses courtes |
| [docs/fr/certificate-verification.md](../../docs/fr/certificate-verification.md) | vérification de l’empreinte et de la signature |
| [docs/fr/technical-analysis.md](../../docs/fr/technical-analysis.md) | cause et expérience |
| [docs/fr/investigation.md](../../docs/fr/investigation.md) | méthode et hypothèses |
| [docs/fr/reproduction.md](../../docs/fr/reproduction.md) | outils et tests |
| [docs/fr/vendor-report.md](../../docs/fr/vendor-report.md) | rapport pour le fournisseur |
| [docs/fr/privacy.md](../../docs/fr/privacy.md) | ce qui a été modifié dans les preuves |
| [docs/fr/repository-index.md](../../docs/fr/repository-index.md) | index des fichiers en français |

## preuves

| fichier | utilité |
|---|---|
| [evidence/README.md](../../evidence/README.md) | sources et masquage, en anglais |
| [evidence/README.fr.md](../../evidence/README.fr.md) | sources et masquage, en français |
| [evidence/logs/tls-failure.log](../../evidence/logs/tls-failure.log) | extrait dépersonnalisé d’une requête échouée |
| [evidence/logs/entitlement-success.log](../../evidence/logs/entitlement-success.log) | extrait dépersonnalisé d’une requête réussie |
| [evidence/tls/server-chain-check.txt](../../evidence/tls/server-chain-check.txt) | vérification de la chaîne du serveur |
| [evidence/tls/server-leaf-certificate.txt](../../evidence/tls/server-leaf-certificate.txt) | détails du certificat du serveur |
| [evidence/tls/intermediate-certificate.txt](../../evidence/tls/intermediate-certificate.txt) | détails du certificat intermédiaire |
| [evidence/screenshots/activation-error.png](../../evidence/screenshots/activation-error.png) | le message d’iOS |
| [evidence/screenshots/activation-pending.png](../../evidence/screenshots/activation-pending.png) | page d’activation de Fizz |
| [evidence/screenshots/wifi-fizz-label.png](../../evidence/screenshots/wifi-fizz-label.png) | nom du fournisseur après l’activation |
| [evidence/screenshots/ims-status.png](../../evidence/screenshots/ims-status.png) | état IMS |

## certificat

| fichier | utilité |
|---|---|
| [certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt](../../certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt) | certificat intermédiaire public de DigiCert, format DER; il appartient à DigiCert et n’est pas sous licence MIT |

## outils et tests

| fichier | utilité |
|---|---|
| [tools/check-tls-chain.sh](../../tools/check-tls-chain.sh) | vérifie si un serveur envoie une chaîne complète |
| [tools/verify-intermediate.sh](../../tools/verify-intermediate.sh) | vérifie le certificat inclus |
| [tools/filter-ios-log.py](../../tools/filter-ios-log.py) | extrait les événements d’activation et masque les identifiants courants |
| [tools/ike-probe.py](../../tools/ike-probe.py) | vérifie la première réponse de la passerelle |
| [tests/run.sh](../../tests/run.sh) | teste les outils shell et exécute tous les autres tests hors ligne |
| [tests/test_ike_probe.py](../../tests/test_ike_probe.py) | analyse des réponses IKE |
| [tests/test_filter.py](../../tests/test_filter.py) | masquage des journaux et retrait des heures |
| [tests/test_docs.py](../../tests/test_docs.py) | liens, traductions, preuves et vie privée |

## source du site Web, non publiée

| fichier | utilité |
|---|---|
| [_config.yml](../../_config.yml) | adresse, titres, descriptions et langues |
| [_layouts/default.html](../../_layouts/default.html) | mise en page et métadonnées |
| [assets/site.css](../../assets/site.css) | styles clairs et sombres |
| [sitemap.xml](../../sitemap.xml) | liste des pages avec leurs versions linguistiques |
| [robots.txt](../../robots.txt) | indique le plan du site aux robots |
| [google1e8c7f6d319b09e3.html](../../google1e8c7f6d319b09e3.html) | fichier de validation du site pour Google Search Console |

## illustrations

| illustration | English | Français |
|---|---|---|
| bannière principale | [SVG](../../assets/en/banner.svg), [mobile](../../assets/en/banner-mobile.svg) | [SVG](../../assets/fr/banner.svg), [mobile](../../assets/fr/banner-mobile.svg) |
| en-tête du guide | [SVG](../../assets/en/part-1.svg), [mobile](../../assets/en/part-1-mobile.svg) | [SVG](../../assets/fr/part-1.svg), [mobile](../../assets/fr/part-1-mobile.svg) |
| en-tête de l’enquête | [SVG](../../assets/en/part-2.svg), [mobile](../../assets/en/part-2-mobile.svg) | [SVG](../../assets/fr/part-2.svg), [mobile](../../assets/fr/part-2-mobile.svg) |
| chaîne de certificats | [SVG](../../assets/en/chain.svg), [mobile](../../assets/en/chain-mobile.svg) | [SVG](../../assets/fr/chain.svg), [mobile](../../assets/fr/chain-mobile.svg) |
| activation avant la solution temporaire | [SVG](../../assets/en/flow-failure.svg), [mobile](../../assets/en/flow-failure-mobile.svg) | [SVG](../../assets/fr/flow-failure.svg), [mobile](../../assets/fr/flow-failure-mobile.svg) |
| activation avec le certificat installé | [SVG](../../assets/en/flow-fixed.svg), [mobile](../../assets/en/flow-fixed-mobile.svg) | [SVG](../../assets/fr/flow-fixed.svg), [mobile](../../assets/fr/flow-fixed-mobile.svg) |
| expérience contrôlée | [SVG](../../assets/en/experiment.svg), [mobile](../../assets/en/experiment-mobile.svg) | [SVG](../../assets/fr/experiment.svg), [mobile](../../assets/fr/experiment-mobile.svg) |
| image de partage, 1280 x 640 | [SVG](../../assets/en/social-preview.svg), [PNG](../../assets/en/social-preview.png) | [SVG](../../assets/fr/social-preview.svg), [PNG](../../assets/fr/social-preview.png) |

icônes : [alert](../../assets/icons/alert.svg), [check](../../assets/icons/check.svg), [download](../../assets/icons/download.svg), [help](../../assets/icons/help.svg), [phone](../../assets/icons/phone.svg), [remove](../../assets/icons/remove.svg), [search](../../assets/icons/search.svg), [shield](../../assets/icons/shield.svg), [toggle](../../assets/icons/toggle.svg). séparateur : [SVG](../../assets/divider.svg).

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

[retour au README](../../README.fr.md)

</div>

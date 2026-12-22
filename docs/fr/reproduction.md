<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../reproduction.md) | **Français**</sub>

# reproduction et outils

il faut un ordinateur pour vérifier le serveur, mais pas d’iPhone ni de compte Fizz.

## outils

| outil | utilité | prérequis |
|---|---|---|
| [check-tls-chain.sh](../../tools/check-tls-chain.sh) `[host] [port]` | le serveur envoie-t-il lui-même une chaîne complète? | OpenSSL 1.1.1+ |
| [verify-intermediate.sh](../../tools/verify-intermediate.sh) `[--offline]` | le certificat inclus est-il authentique et complète-t-il la chaîne? | OpenSSL 1.1.1+ |
| [filter-ios-log.py](../../tools/filter-ios-log.py) `[--no-times] capture.txt` | extraire les événements d’activation et masquer les identifiants courants | Python 3.8+ |
| [ike-probe.py](../../tools/ike-probe.py) `[address ...]` | la passerelle ePDG donne-t-elle une première réponse IKE valide? | Python 3.8+ |

les outils maintiennent la validation des certificats. les deux outils shell s’arrêtent après 15 secondes; utilisez `TIMEOUT` pour changer ce délai. `ike-probe.py` a ses propres délais courts. chaque outil explique son utilisation avec `--help`. leurs messages sont en anglais.

## vérification du serveur

```sh
tools/check-tls-chain.sh
```

| code de sortie | signification |
|---|---|
| `0` | les certificats envoyés par le serveur mènent à une racine de confiance |
| `1` | la vérification a échoué |
| `2` | le test n’a pas pu être effectué, ou un argument n’était pas valide |
| `3` | la vérification a réussi seulement parce que cet ordinateur a déjà un certificat intermédiaire que le serveur n’a pas envoyé |

> [!IMPORTANT]
> le code `0` décrit le serveur qui a répondu. plusieurs serveurs peuvent partager un nom. répétez la vérification, si possible à partir de réseaux différents. une simple connexion TLS réussie est une preuve plus faible, car l’ordinateur peut déjà avoir le certificat intermédiaire.

## journal de l’iPhone

avec libimobiledevice, déverrouillez l’iPhone, acceptez la demande de confiance, puis enregistrez pendant que vous activez les appels Wi-Fi :

```sh
idevicepair validate
idevicesyslog --no-colors > capture.txt
tools/filter-ios-log.py --no-times capture.txt > events.txt
```

`MissingIntermediate` suivi de `-1202` correspond à l’échec décrit ici. l’enregistrement en direct peut perdre des lignes. l’absence d’un message ne prouve donc pas qu’un événement n’a pas eu lieu.

> [!CAUTION]
> les journaux bruts contiennent des numéros de téléphone, des noms de réseaux et d’autres données privées. le filtre masque les formats courants, mais il ne reconnaît ni les noms ni tous les identifiants. des heures exactes peuvent aussi aider un fournisseur à vous identifier. lisez chaque ligne avant de partager quoi que ce soit.

## vérification de la passerelle

```sh
tools/ike-probe.py
```

l’outil envoie le premier message IKE avec les réglages d’Apple pour Fizz, puis vérifie l’en-tête, le contenu et les algorithmes choisis dans la réponse. ce premier échange n’est pas authentifié. une réponse valide ne prouve donc pas qui a répondu. l’outil ne teste ni la carte SIM, ni l’autorisation, ni les appels.

## tests

```sh
tests/run.sh
```

[run.sh](../../tests/run.sh) fonctionne hors ligne. il couvre les chaînes sans certificat intermédiaire ou qui en comptent un ou plusieurs, avec et sans la racine, une copie locale qui complète la chaîne, les réponses illisibles d’OpenSSL, les arguments non valides, les délais, les réponses sans fin, les interruptions et l’empreinte publiée. il exécute aussi [test_ike_probe.py](../../tests/test_ike_probe.py), [test_filter.py](../../tests/test_filter.py) et [test_docs.py](../../tests/test_docs.py).

les outils shell ont été exécutés sous Linux avec bash en mode POSIX, avec dash et avec les utilitaires BusyBox. ils sont écrits de façon à éviter les options propres à GNU, mais nous ne les avons pas exécutés sous macOS ni BSD. macOS fournit LibreSSL plutôt qu’OpenSSL, ce que nous n’avons pas testé non plus. si un outil y renvoie le code `2`, installez OpenSSL 1.1.1 ou une version plus récente.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

précédent : [enquête](investigation.md) · [retour au README](../../README.fr.md) · suivant : [rapport technique](vendor-report.md)

</div>

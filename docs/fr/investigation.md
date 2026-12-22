<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../investigation.md) | **Français**</sub>

# enquête

cette page décrit la méthode, et non une chronologie. les heures et la suite des événements sont omises. les lignes de journal sont abrégées et dépersonnalisées, et les commandes sont présentées sous une forme épurée et équivalente. [pourquoi](privacy.md).

## 1. symptôme

le service mobile fonctionnait avec une ligne Fizz. l’activation des appels Wi-Fi produisait ce message :

```text
To allow Wi-Fi calling on this account, contact Fizz.
```

## 2. réglages du fournisseur

Apple distribue les réglages des fournisseurs dans des fichiers appelés « carrier bundles ». nous avons lu celui de Fizz, `Videotron_Fizz_ca`, avec un outil d’analyse.

| réglage | valeur |
|---|---|
| nom des appels Wi-Fi | `WiFi Fizz` |
| serveur d’autorisation | `https://ses.videotron.com` |
| passerelle d’appel (ePDG) | `epdg.epc.mnc500.mcc302.pub.3gppnetwork.org` |
| `EnableWiFiCallingWithoutEntitlement` | `false` |

ces réglages prévoient les appels Wi-Fi pour Fizz et indiquent que l’activation dépend du serveur d’autorisation.

## 3. état IMS

l’iPhone affichait [la voix et les SMS par IMS](../../evidence/screenshots/ims-status.png) sur le réseau LTE. un problème général de service était donc moins probable. cela ne montre pas que les appels Wi-Fi fonctionnaient.

## 4. journal système

l’iPhone était branché à un ordinateur Linux avec libimobiledevice :

```sh
idevicepair validate
idevicesyslog --no-colors > capture.txt
```

la première commande vérifie le jumelage des appareils. la seconde enregistre le journal système. `CommCenter` a révélé le serveur :

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
```

## 5. hypothèses

| hypothèse | observation | conclusion |
|---|---|---|
| la ligne n’était pas configurée pour les appels Wi-Fi | le serveur a renvoyé une réponse d’autorisation positive une fois la connexion TLS réussie; la configuration du compte s’est ensuite terminée | pas la cause directe de l’échec TLS; non exclue comme facteur possible |
| RPV ou routage | même erreur avec et sans RPV | pas la cause directe |
| serveur non disponible | le serveur a répondu depuis tous les réseaux utilisés | non appuyée |

## 6. corrections apportées pendant l’enquête

**la vérification du serveur.** un premier test `openssl` indiquait déjà `unable to verify the first certificate`. nous avions seulement noté que le serveur répondait. cette étape utilisait aussi `curl -k`, qui ignore les erreurs de certificat. les [outils de ce dépôt](reproduction.md) maintiennent la validation des certificats.

**un téléphone qui fonctionne.** les appels Wi-Fi n’ont pas cessé immédiatement sans le certificat, ce qui laissait croire qu’il n’était plus nécessaire. les journaux ont montré que les nouvelles requêtes échouaient.

## 7. l’échec TLS

```text
trustd: cert[0]: MissingIntermediate =(leaf)[force]> 0
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter(CFNetwork): Task <uuid>.<n> HTTP load failed, 0/0 bytes (error code: -1202 [3:-9807])
```

nous avons ensuite compté les certificats envoyés par le serveur et testé le sien avec le certificat intermédiaire publié :

```sh
openssl s_client -connect ses.videotron.com:443 -servername ses.videotron.com -showcerts </dev/null
openssl verify -untrusted intermediate.pem leaf.pem
```

le serveur a envoyé un seul certificat. avec le certificat intermédiaire, la validation a réussi.

## 8. l’expérience

nous avons comparé deux conditions à plusieurs reprises : sans le certificat intermédiaire et avec le certificat installé. toutes les requêtes consignées ont échoué sans lui et réussi avec lui. l’échec est revenu lorsqu’il était de nouveau absent. rien d’autre n’a été modifié volontairement. avec le certificat installé, Fizz a affiché une [page d’activation](../../evidence/screenshots/activation-pending.png) et les appels Wi-Fi ont pu être activés. voir l’[analyse](technical-analysis.md#lexpérience).

## 9. archives des journaux

les journaux conservés par le téléphone ont aussi été exportés et décodés avec [macos-UnifiedLogs](https://github.com/mandiant/macos-UnifiedLogs) :

```sh
idevicesyslog archive logs.tar
unifiedlog_iterator --mode log-archive --input logs --format jsonl --output decoded.jsonl
```

un enregistrement en direct peut perdre des lignes. les journaux conservés ont donc servi à compléter le relevé. aucune des deux sources n’est publiée en entier.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

précédent : [analyse technique](technical-analysis.md) · [retour au README](../../README.fr.md) · suivant : [reproduction et outils](reproduction.md)

</div>

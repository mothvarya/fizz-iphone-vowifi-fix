<sub>[Guide et aperçu](../../README.fr.md) · [Index du dépôt](repository-index.md) · [Preuves](../../evidence/README.fr.md) · [English](../vendor-report.md) | **Français**</sub>

# Rapport technique pour Fizz et Vidéotron

**Objet :** configuration incomplète de la chaîne de certificats TLS, observée sur `ses.videotron.com:443`, qui nuit à l’activation des appels Wi-Fi

**État :** prêt. Aucune confirmation ni correction n’est consignée ici.

Ce rapport est offert de bonne foi pour faciliter une correction technique. Il décrit ce que nous avons observé et ne se prononce pas sur l’origine de cette configuration.

## Résumé

Au moment des tests, le certificat du serveur d’autorisation de Vidéotron était valide et correspondait à son nom d’hôte. Le serveur qui a répondu à nos vérifications n’a pas envoyé le certificat intermédiaire qui l’a signé. Un client qui ne peut pas l’obtenir autrement n’est pas en mesure d’établir une chaîne de confiance. Sur l’iPhone testé, les demandes d’autorisation pour les appels Wi-Fi et RCS se sont alors arrêtées avant HTTP. Nous avons testé un seul appareil sur une seule ligne et ne savons pas si d’autres clients sont touchés, ni combien.

| Élément | Valeur |
|---|---|
| Point de terminaison | `ses.videotron.com:443` |
| Portée | Une seule adresse publique pour ce nom, vérifiée à partir de plusieurs réseaux en décembre 2026; serveurs individuels non identifiés |
| Envoyé | [Certificat du serveur](../../evidence/tls/server-leaf-certificate.txt) seulement |
| Certificat intermédiaire manquant | `DigiCert Global G2 TLS RSA SHA256 2020 CA1` |
| Erreurs iOS | `MissingIntermediate`, `-9807`, `NSURLErrorDomain -1202` |
| Message affiché | « To allow Wi-Fi calling on this account, contact Fizz. » |

## Journal du client

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter: <context> getEntitlement, Posting result AttemptFailed: STATUS_TEMPORARY_FAILURE
```

Ces lignes sont un extrait abrégé et dépersonnalisé. Lors des essais infructueux, la connexion a pris fin avant HTTP et EAP-AKA. Les journaux d’application peuvent donc ne rien contenir. Les traces de négociations TLS interrompues par le client après la réception du certificat peuvent être plus utiles.

## Reproduction

```sh
openssl s_client -connect ses.videotron.com:443 -servername ses.videotron.com -showcerts </dev/null
```

Lors de notre dernière vérification, en décembre 2026, la commande montrait un seul certificat et `Verify return code: 21 (unable to verify the first certificate)`.

## Correction recommandée

Nous suggérons de confirmer d’abord la configuration actuelle, car elle a pu changer. Si la chaîne est toujours incomplète, chaque point de terminaison TLS du service, y compris chaque nœud derrière un répartiteur de charge, pourrait être configuré pour envoyer :

1. Le certificat actuel du serveur
2. Le ou les certificats intermédiaires qui le relient à une racine publique

Pour le certificat que nous avons observé, le certificat intermédiaire était `DigiCert Global G2 TLS RSA SHA256 2020 CA1`, mis à disposition par [DigiCert](https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt). Si le certificat ou son émetteur a changé, c’est la chaîne fournie avec le certificat actuel qui s’applique.

Il n’est normalement pas nécessaire d’envoyer la racine. Rien de ce que nous avons observé n’exige un nouveau certificat. Le certificat observé est valide jusqu’au début de mars 2027. Inclure la chaîne complète dans le processus de renouvellement peut aider à maintenir la correction.

Le certificat observé couvre aussi `sesmr.videotron.com` et `sesqy.videotron.com`. Lors de notre dernière vérification, en décembre 2026, les deux envoyaient aussi ce seul certificat, sans le certificat intermédiaire.

Certains clients peuvent compenser une chaîne incomplète. Le certificat du serveur indique une adresse pour télécharger son certificat intermédiaire, et la documentation d’Apple précise qu’iOS [peut télécharger un certificat intermédiaire manquant](https://developer.apple.com/documentation/security/sectrustsetnetworkfetchallowed%28_:_:%29). Lors des essais infructueux, iOS a tout de même signalé `MissingIntermediate`; nous ne savons pas pourquoi aucun téléchargement n’a abouti. L’envoi de la chaîne complète élimine cette dépendance.

## Validation

- Vérifier chaque nœud directement, et pas seulement le nom partagé.
- Utiliser un client qui n’a pas de copie du certificat intermédiaire. [check-tls-chain.sh](../../tools/check-tls-chain.sh) renvoie le code `3` quand seule une copie locale complète la chaîne.
- Confirmer que le serveur envoie son certificat et chaque certificat intermédiaire, et que le code de retour est `0`. La chaîne observée compterait deux certificats.
- Ne pas se fier à un téléphone déjà activé : il peut conserver une autorisation antérieure. Chercher une nouvelle demande d’autorisation qui réussit.
- Tester l’activation sur un iPhone sans la solution temporaire, y compris la configuration du compte, l’enregistrement IMS et les appels entrants et sortants.

## Preuves

Toutes les requêtes consignées ont échoué sans le certificat intermédiaire sur le téléphone et réussi avec lui. L’échec est revenu lorsqu’il était de nouveau absent. L’échantillon est petit et les nombres exacts ne sont pas publiés ([analyse](technical-analysis.md#lexpérience)). Ces résultats appuient la solution de contournement temporaire côté client sur ce téléphone. Ils n’excluent pas d’autres facteurs et ne décrivent pas l’état actuel du serveur.

## Attribution

Ce problème a été étudié et documenté de façon indépendante par [mothvarya](https://github.com/mothvarya). Si ce rapport aide à le corriger, une mention de la recherche d’origine dans toute communication publique à ce sujet serait appréciée.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

Précédent : [Reproduction et outils](reproduction.md) · [Retour au README](../../README.fr.md) · Suivant : [Vie privée](privacy.md)

</div>

<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../technical-analysis.md) | **Français**</sub>

# analyse technique

## déroulement de l’activation

1. la personne active les appels Wi-Fi.
2. `CommCenter` communique avec le serveur d’autorisation (entitlement) du fournisseur. pour Fizz, les réglages d’Apple que nous avons lus indiquent `https://ses.videotron.com`.
3. le serveur authentifie la carte SIM avec EAP-AKA et renvoie l’autorisation.
4. iOS ouvre un tunnel IKEv2/IPsec vers la passerelle d’appel (ePDG) et y enregistre la voix IMS.

lors des essais infructueux, le processus s’est arrêté à l’étape 2, pendant la validation TLS. aucune réponse HTTP n’a été reçue.

## la chaîne de certificats

<picture><source media="(max-width: 640px)" srcset="../../assets/fr/chain-mobile.svg"><img src="../../assets/fr/chain.svg" width="100%" alt="le certificat du serveur est signé par le certificat intermédiaire DigiCert, qui n’était pas envoyé; celui-ci est signé par la racine DigiCert, déjà présente sur l’iPhone"></picture>

| certificat | rôle | source habituelle |
|---|---|---|
| `ses.videotron.com` | serveur (leaf) | serveur |
| `DigiCert Global G2 TLS RSA SHA256 2020 CA1` | intermédiaire | serveur |
| `DigiCert Global Root G2` | racine | magasin de certificats du client |

une racine de confiance ne suffit pas à elle seule. le client doit aussi obtenir le certificat intermédiaire qui la relie au certificat du serveur. TLS 1.3 permet à un serveur d’omettre une ancre de confiance que les clients sont réputés avoir ([RFC 8446, section 4.4.2](https://www.rfc-editor.org/rfc/rfc8446#section-4.4.2)). un certificat intermédiaire n’est normalement pas une ancre de confiance. le tableau montre la chaîne que nous avons observée; d’autres serveurs utilisent d’autres chaînes.

certains clients peuvent compenser une chaîne incomplète en utilisant une copie déjà enregistrée du certificat intermédiaire ou en le téléchargeant à l’adresse indiquée dans le certificat du serveur. un même serveur peut donc être joint par un client et non par un autre.

## vérification indépendante du serveur

OpenSSL, avec le magasin de certificats du système, en décembre 2026 ([résultat](../../evidence/tls/server-chain-check.txt)) :

```text
Certificates sent: 1
Verification error: 20 at 0 depth lookup: unable to get local issuer certificate
Result: issuer certificate missing (incomplete chain or untrusted issuer)
```

quand nous avons ajouté le certificat intermédiaire, sans autre changement, le certificat du serveur a été validé. il était valide et correspondait au nom d’hôte ([détails](../../evidence/tls/server-leaf-certificate.txt)). le nom menait alors à une seule adresse publique, qui a donné le même résultat depuis chaque réseau utilisé. nous n’avons pas identifié les serveurs individuels derrière cette adresse.

## codes d’erreur

| valeur du journal | signification |
|---|---|
| `MissingIntermediate` | l’émetteur du certificat du serveur est introuvable |
| `-9807` | `errSSLXCertChainInvalid` : chaîne de certificats non valide |
| `-1202` | `NSURLErrorServerCertificateUntrusted` |

Apple documente [`-9807`](https://developer.apple.com/documentation/security/errsslxcertchaininvalid) et [`-1202`](https://developer.apple.com/documentation/foundation/nsurlerrorservercertificateuntrusted-swift.var). `MissingIntermediate` est le texte écrit par iOS dans le journal; nous n’avons trouvé aucune documentation publique d’Apple à ce sujet.

## pourquoi iOS affiche « contact Fizz »

```text
Preferences(TelephonyPreferences): Asked for requestCarrierController when provisioning status is not-allowed. Returning generic error alert controller
Preferences(CoreFoundation): Bundle: <private>, key: <private>, value: , table: TelephonyPreferences, localizationNames: (null), result: To allow Wi-Fi calling on this account, contact %@.
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
```

iOS a chargé l’alerte avant d’envoyer la requête. le texte ne pouvait donc pas refléter le résultat de cet essai. un essai réussi a aussi chargé le même texte.

## l’expérience

<picture><source media="(max-width: 640px)" srcset="../../assets/fr/experiment-mobile.svg"><img src="../../assets/fr/experiment.svg" width="100%" alt="les requêtes ont échoué sans le certificat intermédiaire et réussi avec le certificat installé"></picture>

| condition | requêtes consignées | réponse |
|---|---|---|
| sans le certificat intermédiaire | échec dans tous les cas | `-1202` |
| avec le certificat installé | réussite dans tous les cas | HTTP `200` |

chaque condition a été testée à plusieurs reprises. l’échantillon est petit, mais le résultat a suivi le certificat : l’échec est revenu lorsqu’il était de nouveau absent. les conditions du côté du serveur échappaient à notre contrôle. les nombres exacts ne sont [pas publiés](privacy.md); les lignes de journal de ce document sont des extraits abrégés et dépersonnalisés de requêtes [échouées](../../evidence/logs/tls-failure.log) et [réussies](../../evidence/logs/entitlement-success.log).

## ce que montre chaque étape

| étape | observé dans les journaux | ce que cela ne montre pas |
|---|---|---|
| réponse d’autorisation | HTTP `200` et `VoWiFi Entitlement:Allowed` | que la configuration du compte est terminée |
| configuration du compte | la configuration du compte s’est terminée | que le téléphone est enregistré |
| enregistrement IMS | voix enregistrée par Wi-Fi | que les appels aboutissent ou transmettent le son |
| enregistrement RCS | RCS enregistré par Wi-Fi | que des messages peuvent être envoyés ou reçus |
| appel vocal | un appel sortant établi; le correspondant a décroché | les appels entrants, la qualité du son, sa transmission dans les deux sens ou la fiabilité à long terme |

## enregistrement IMS et RCS

la voix et RCS s’enregistrent séparément. iOS écrit le même message « IMS registration » pour les deux; la catégorie du journal les distingue, `sip.reg.ims` pour la voix et `sip.reg.laz` pour RCS. lors de notre test, les deux se sont enregistrés par Wi-Fi.

RCS utilise la même demande d’autorisation que les appels Wi-Fi. l’envoi et la réception de messages RCS n’ont pas été testés.

sans le certificat, les nouvelles demandes d’autorisation échouaient, mais une activation existante n’a pas cessé immédiatement. nous ignorons combien de temps elle aurait duré.

## vérification d’un appel

un appel sortant a été lancé par Wi-Fi et le correspondant a décroché. ni la qualité du son ni sa transmission dans les deux sens n’ont été vérifiées. les journaux d’enregistrement et d’appel [ne sont pas publiés](privacy.md).

## faits confirmés et interprétation

**confirmé par les journaux ou par des vérifications directes**

- le serveur qui a répondu à nos vérifications a envoyé un seul certificat.
- iOS l’a refusé avec `MissingIntermediate`.
- les requêtes consignées ont échoué sans le certificat intermédiaire et réussi avec lui. l’échec est revenu lorsqu’il était de nouveau absent.
- l’échec était le même avec et sans RPV.

**interprétation**

- iOS ne semble pas avoir téléchargé lui-même le certificat manquant. la documentation d’Apple indique qu’une évaluation de confiance [peut télécharger un certificat intermédiaire manquant](https://developer.apple.com/documentation/security/sectrustsetnetworkfetchallowed%28_:_:%29) et que cette option est activée par défaut pour TLS. le certificat du serveur contient une adresse de téléchargement, mais le journal affiche tout de même `MissingIntermediate`. nous ne savons pas si `CommCenter` désactive cette option ou si un téléchargement a échoué.
- les appels Wi-Fi ont peut-être continué après la suppression parce que l’iPhone avait conservé une autorisation antérieure. les journaux sont compatibles avec cette explication, mais nous n’avons pas étudié la façon dont iOS la conserve.
- d’autres iPhone fonctionnent peut-être parce qu’ils en ont une copie. cela n’a pas été testé.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

précédent : [vérification du certificat](certificate-verification.md) · [retour au README](../../README.fr.md) · suivant : [enquête](investigation.md)

</div>

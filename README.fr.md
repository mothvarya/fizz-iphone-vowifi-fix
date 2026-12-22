<div align="center">

<picture><source media="(max-width: 640px)" srcset="assets/fr/banner-mobile.svg"><img src="assets/fr/banner.svg" width="100%" alt="appels Wi-Fi chez Fizz : un certificat TLS intermédiaire manquant"></picture>

[English](README.md) | **Français**

### [je veux simplement activer les appels Wi-Fi](#partie-i--guide-dutilisation)

### [je veux comprendre l’enquête technique](#partie-ii--enquête-technique)

</div>

# appels Wi-Fi Fizz sur iPhone : un certificat TLS intermédiaire manquant

impossible d’activer les appels Wi-Fi avec Fizz? si votre iPhone affiche « To allow Wi-Fi calling on this account, contact Fizz », il peut manquer un certificat sur le serveur qui autorise les appels Wi-Fi. cette page explique comment vérifier la situation et décrit une solution temporaire pour l’iPhone. la correction durable doit se faire sur le serveur.

Cette recherche indépendante est offerte de bonne foi pour aider la clientèle touchée et faciliter l’enquête technique. Elle n’est ni affiliée à Fizz, Vidéotron, Apple ou DigiCert, ni approuvée par ces entreprises, ni réalisée en leur nom.

<picture><source media="(max-width: 640px)" srcset="assets/fr/part-1-mobile.svg"><img src="assets/fr/part-1.svg" width="100%" alt="partie I : guide d’utilisation"></picture>

## partie I : guide d’utilisation

[le message](#le-message-derreur) · [ce qui se passe](#ce-qui-se-passe) · [est-ce votre cas?](#est-ce-votre-cas) · [déjà corrigé?](#le-problème-est-il-déjà-corrigé) · [sécurité](#le-certificat-est-il-sûr) · [installer](#installer-le-certificat) · [activer](#activer-les-appels-wi-fi-et-vérifier) · [supprimer](#supprimer-le-certificat) · [dépannage](#si-cela-na-pas-fonctionné) · [questions](#questions-courantes)

vous n’avez pas besoin d’un ordinateur pour suivre ces étapes.

### le message d’erreur

quand vous activez les appels Wi-Fi, l’iPhone affiche :

```text
To allow Wi-Fi calling on this account, contact Fizz.
```

<p align="center"><img src="evidence/screenshots/activation-error.png" width="320" alt="écran des appels Wi-Fi de l’iPhone avec le message : To allow Wi-Fi calling on this account, contact Fizz"></p>

notre iPhone était en anglais. sur un appareil en français, le texte sera différent. nous n’avons pas relevé sa formulation exacte.

### ce qui se passe

avant d’activer les appels Wi-Fi, votre iPhone demande une autorisation à un serveur. pour Fizz, une marque de Vidéotron, ce serveur est `ses.videotron.com`. pour établir une connexion sécurisée, l’iPhone a besoin de deux certificats qui mènent à un certificat qu’il connaît déjà. au moment de nos tests, le serveur n’envoyait que le premier.

l’iPhone a donc mis fin à la connexion, ce qui est le comportement prévu, et n’a reçu aucune réponse à sa demande. le message mentionne le compte. dans notre cas, toutefois, le serveur a renvoyé une réponse d’autorisation positive une fois le certificat manquant présent sur l’iPhone.

cela décrit la situation que nous avons étudiée. il ne faut pas en conclure que d’autres lignes, d’autres téléphones ou d’autres connexions sécurisées ont le même problème.

### est-ce votre cas?

ce guide peut vous aider si **toutes** ces conditions sont remplies :

- votre ligne est chez Fizz et le service mobile fonctionne.
- vous voyez le message ci-dessus, ou son équivalent en français, quand vous activez les appels Wi-Fi.
- vous avez désactivé puis réactivé les appels Wi-Fi une fois, et le message est revenu.

> [!IMPORTANT]
> le même message peut avoir d’autres causes, comme un téléphone incompatible ou une ligne qui n’est pas encore prête pour les appels Wi-Fi. n’installez pas le certificat seulement parce que vous voyez ce message. vérifiez d’abord si le serveur envoie toujours une chaîne incomplète.

le message à l’écran n’indique pas la raison. une vérification du serveur, décrite à la section suivante, montre ce que le serveur envoie. le [journal système](docs/fr/reproduction.md#journal-de-liphone) de l’iPhone peut montrer ce qui s’est passé sur votre propre téléphone, mais il faut un ordinateur pour le lire.

### le problème est-il déjà corrigé?

1. essayez de nouveau d’activer les appels Wi-Fi. s’ils fonctionnent, vous n’avez peut-être pas besoin de ce guide. cela ne montre pas que le serveur a été corrigé, car un iPhone déjà activé peut continuer de fonctionner un certain temps.
2. dans votre navigateur, utilisez un outil public de vérification TLS, comme [Qualys SSL Labs](https://www.ssllabs.com/ssltest/), et entrez `ses.videotron.com`. un résultat comme « Chain issues: Incomplete » indique que le serveur joint n’a pas envoyé la chaîne complète à ce moment-là. nous n’avons pas utilisé ce service pour nos propres tests.
3. si vous avez un ordinateur, exécutez [notre vérification](docs/fr/reproduction.md#vérification-du-serveur).

lors de notre dernière vérification, en décembre 2026, la seule adresse publique associée à ce nom envoyait une chaîne incomplète. la situation a pu changer. un seul bon résultat ne montre pas que tous les serveurs ont été mis à jour, car plusieurs peuvent partager le même nom.

### le certificat est-il sûr?

l’installation manuelle d’un certificat demande toujours de la prudence, et nous ne pouvons pas garantir qu’elle est sans risque. ce certificat est publié par DigiCert, une autorité de certification publique. son rôle est de relier le certificat d’un serveur à un certificat racine de DigiCert déjà présent dans iOS. ce n’est pas un nouveau certificat racine. nous l’avons testé sur un seul iPhone et n’avons pas étudié tous ses effets possibles.

normalement, un serveur envoie ce certificat à chaque connexion, et l’appareil n’a pas besoin d’en garder une copie. l’installer soi-même est différent : une copie reste sur votre iPhone jusqu’à ce que vous la supprimiez. elle ne peut aider que cet iPhone et ne change rien sur le serveur. il s’agit d’une solution temporaire, et non d’une correction permanente.

si vous décidez de l’installer, prenez ces précautions :

- téléchargez-le uniquement à l’adresse de DigiCert indiquée plus bas. vérifiez que l’adresse commence par `https://cacerts.digicert.com/`.
- n’installez jamais un certificat que quelqu’un d’autre vous envoie pour régler ce problème.
- **n’activez pas** la confiance totale pour ce certificat dans les réglages de confiance des certificats. ce n’est pas nécessaire.
- n’installez rien si le nom est différent de celui indiqué plus bas.

> [!NOTE]
> vérifier le nom sur l’iPhone est utile, mais ce n’est pas une preuve, car un nom peut être copié. le téléchargement direct chez DigiCert, en HTTPS, est une protection importante. pour une vérification plus solide, utilisez un ordinateur afin de [comparer l’empreinte du certificat](docs/fr/certificate-verification.md).

### installer le certificat

<table>
<tr>
<td width="72" align="center"><img src="assets/icons/download.svg" width="40" alt="télécharger"></td>
<td><b>1. télécharger le fichier</b><br>sur votre iPhone, ouvrez ce lien officiel de DigiCert :<br><a href="https://cacerts.digicert.com/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt">DigiCert Global G2 TLS RSA SHA256 2020 CA1</a><br>dans Chrome, touchez <b>Save…</b> (Enregistrer) au bas de l’écran.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/search.svg" width="40" alt="ouvrir le fichier"></td>
<td><b>2. ouvrir le fichier</b><br>à la fin du téléchargement, touchez <b>OPEN IN…</b> (Ouvrir dans), puis <b>Open in Downloads</b> (Ouvrir dans les téléchargements). dans l’app Fichiers, touchez le fichier qui se termine par <code>.crt</code>. iOS affiche <b>Profile Downloaded</b> (Profil téléchargé). touchez <b>Close</b> (Fermer). rien n’est encore installé.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/phone.svg" width="40" alt="réglages de l’iPhone"></td>
<td><b>3. ouvrir le profil</b><br>ouvrez <b>Réglages</b> et touchez <b>Profil téléchargé</b>. si vous ne le voyez pas, allez dans <b>Réglages &gt; Général &gt; VPN et gestion de l’appareil</b> et touchez le profil DigiCert.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/shield.svg" width="40" alt="vérifier"></td>
<td><b>4. vérifier le nom</b><br>ce doit être exactement <code>DigiCert Global G2 TLS RSA SHA256 2020 CA1</code>. si les détails indiquent un émetteur, ce devrait être <code>DigiCert Global Root G2</code>. à la moindre différence, arrêtez et supprimez le profil.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/check.svg" width="40" alt="installer"></td>
<td><b>5. installer</b><br>touchez <b>Installer</b> en haut à droite, entrez votre code si on vous le demande, puis confirmez. c’est un certificat intermédiaire : vous n’avez pas besoin d’activer la confiance totale.</td>
</tr>
</table>

ces étapes décrivent Chrome sur un iPhone en anglais. les traductions entre parenthèses sont les nôtres : les boutons peuvent différer sur un appareil en français, dans Safari ou selon la version d’iOS. nous n’avons pas de captures de ces écrans d’installation.

### activer les appels Wi-Fi et vérifier

<table>
<tr>
<td width="72" align="center"><img src="assets/icons/toggle.svg" width="40" alt="interrupteur"></td>
<td><b>1. activer</b><br>connectez-vous au Wi-Fi. ouvrez les réglages <b>Cellulaire</b>, choisissez votre ligne Fizz si vous en avez plusieurs, puis ouvrez <b>Appels Wi-Fi</b>. sur certaines versions, l’option se trouve dans <b>Réglages &gt; Apps &gt; Téléphone</b>. l’ancien message peut apparaître une dernière fois. attendez une minute, puis réessayez une fois.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/phone.svg" width="40" alt="page d’activation"></td>
<td><b>2. suivre la page de Fizz</b><br>si une page indique que l’activation est en cours, attendez jusqu’à cinq minutes, puis réactivez les appels Wi-Fi. si on vous demande une adresse d’urgence, entrez votre vraie adresse.</td>
</tr>
<tr>
<td align="center"><img src="assets/icons/check.svg" width="40" alt="résultat"></td>
<td><b>3. vérifier le résultat</b><br>ouvrez le centre de contrôle. le nom du fournisseur devrait devenir <b>WiFi Fizz</b>. cela indique que l’iPhone est enregistré pour les appels Wi-Fi. pour vérifier que les appels fonctionnent, faites un court appel et demandez à quelqu’un de vous rappeler.</td>
</tr>
</table>

| page d’activation de Fizz | nom du fournisseur après l’activation |
|:---:|:---:|
| <img src="evidence/screenshots/activation-pending.png" width="260" alt="page de Fizz en anglais : Wi-Fi calling is pending activation. Activation may take up to 5 minutes."> | <img src="evidence/screenshots/wifi-fizz-label.png" width="260" alt="nom du fournisseur dans le centre de contrôle : WiFi Fizz"> |

évitez de multiplier les essais. iOS peut limiter les demandes d’activation répétées.

### supprimer le certificat

nous suggérons de garder le certificat jusqu’à ce que le serveur envoie une chaîne complète. lors de notre test, les demandes d’autorisation ont recommencé à échouer après sa suppression. quand une [nouvelle vérification](#le-problème-est-il-déjà-corrigé) montre une chaîne complète, vous ne devriez plus en avoir besoin.

pour le supprimer, allez dans **Réglages > Général > VPN et gestion de l’appareil**, touchez le certificat DigiCert, puis supprimez-le et confirmez. utilisez ensuite les appels Wi-Fi pendant quelques jours. s’ils cessent de fonctionner, vérifiez de nouveau le serveur.

### si cela n’a pas fonctionné

1. supprimez le certificat s’il n’a rien changé.
2. redémarrez l’iPhone et réessayez une fois sur un autre réseau Wi-Fi, sans RPV (VPN).
3. communiquez avec Fizz. expliquez que l’activation des appels Wi-Fi échoue et transmettez ce texte :

```text
L’activation des appels Wi-Fi échoue sur
iPhone. Pourriez-vous vérifier si le serveur
d’autorisation ses.videotron.com:443 envoie sa
chaîne de certificats TLS complète, avec
chaque certificat intermédiaire? Lors d’un
test indépendant en décembre 2026, « DigiCert
Global G2 TLS RSA SHA256 2020 CA1 » n’était
pas envoyé. Quand il manque, iOS peut signaler
MissingIntermediate et NSURLErrorDomain -1202.
```

> [!CAUTION]
> Ne vous fiez pas à ce guide pour les appels d’urgence. Nous n’avons pas testé les appels au 911 par Wi-Fi, ni avant ni après la solution temporaire.

### questions courantes

**est-ce que cela change la façon dont mon iPhone vérifie les autres sites?** il peut aider l’iPhone à compléter la chaîne d’autres sites qui utilisent le même certificat DigiCert. il n’est pas conçu pour faire accepter des sites que l’iPhone ne reconnaît pas. nous n’avons pas testé d’autres effets.

**dois-je supprimer ma carte eSIM?** la supprimer n’ajouterait pas le certificat manquant. nous ne le recommandons donc pas pour ce problème.

**est-ce que cela fonctionne sur tous les iPhone?** nous avons testé un seul iPhone. nous ne pouvons pas garantir le même résultat sur le vôtre.

autres réponses : [foire aux questions](docs/fr/faq.md).

<p align="center"><img src="assets/divider.svg" alt=""></p>

<picture><source media="(max-width: 640px)" srcset="assets/fr/part-2-mobile.svg"><img src="assets/fr/part-2.svg" width="100%" alt="partie II : enquête technique"></picture>

## partie II : enquête technique

[sommaire](#sommaire) · [méthode](#méthode-denquête) · [chaîne](#analyse-de-la-chaîne-de-certificats-tls) · [expérience](#expérience-contrôlée) · [CommCenter](#preuves-commcenter) · [IMS et RCS](#enregistrement-ims-et-rcs) · [appel](#vérification-dun-appel) · [outils](#outils-de-diagnostic) · [correction](#correction-recommandée-du-côté-du-serveur) · [limites](#limites-de-la-recherche) · [divulgation](#état-de-la-divulgation) · [attribution](#attribution) · [index](#index-complet-du-dépôt)

### sommaire

en décembre 2026, `ses.videotron.com:443`, le serveur d’autorisation (entitlement) indiqué dans les réglages d’Apple pour Fizz, envoyait son propre certificat sans le certificat intermédiaire `DigiCert Global G2 TLS RSA SHA256 2020 CA1`. l’iPhone testé a mis fin à la connexion avec `MissingIntermediate` et `NSURLErrorDomain -1202`. ses demandes d’autorisation n’ont reçu aucune réponse, et l’activation des appels Wi-Fi (VoWiFi) ne s’est pas terminée.

| constat | résultat |
|---|---|
| certificats envoyés par l’adresse testée | 1, celui du serveur seulement |
| requêtes sans le certificat intermédiaire sur le téléphone | toutes les requêtes consignées ont échoué |
| avec le certificat installé | toutes les requêtes consignées ont réussi, HTTP `200` |
| même échec avec et sans RPV | oui |
| appel sortant par Wi-Fi | 1 appel établi; le correspondant a décroché |

une demande d’autorisation acceptée, une configuration de compte terminée, un enregistrement IMS, un enregistrement RCS et un appel vocal qui fonctionne sont des étapes distinctes. [ce que montre chaque résultat](docs/fr/technical-analysis.md#ce-que-montre-chaque-étape).

### méthode d’enquête

1. lire les réglages qu’Apple prévoit pour Fizz afin de trouver le serveur d’autorisation et la passerelle d’appel.
2. enregistrer le journal système de l’iPhone pendant l’activation.
3. examiner les hypothèses : configuration du compte, RPV et routage, disponibilité du serveur.
4. vérifier la chaîne de certificats du serveur de façon indépendante avec OpenSSL.
5. changer une seule chose, le certificat intermédiaire, et comparer les résultats avec et sans lui.

les heures, les nombres exacts et la suite des événements sont omis pour protéger la vie privée. voir [vie privée et traitement des données](docs/fr/privacy.md). méthode : [enquête](docs/fr/investigation.md).

### analyse de la chaîne de certificats TLS

<picture><source media="(max-width: 640px)" srcset="assets/fr/chain-mobile.svg"><img src="assets/fr/chain.svg" width="100%" alt="chaîne de certificats : le certificat du serveur est signé par le certificat intermédiaire DigiCert, qui n’était pas envoyé; celui-ci est signé par la racine DigiCert, déjà présente sur l’iPhone"></picture>

le certificat racine présent sur l’iPhone n’a pas signé directement celui du serveur. un certificat intermédiaire l’a fait. sans lui, un client qui ne peut pas l’obtenir autrement n’a aucun moyen de relier les deux. c’est la chaîne que nous avons observée sur ce serveur. d’autres serveurs TLS utilisent d’autres chaînes, qui comptent parfois plusieurs certificats intermédiaires.

<picture><source media="(max-width: 640px)" srcset="assets/fr/flow-failure-mobile.svg"><img src="assets/fr/flow-failure.svg" width="100%" alt="avant : iPhone, serveur, validation TLS, maillon manquant, non activé"></picture>

<picture><source media="(max-width: 640px)" srcset="assets/fr/flow-fixed-mobile.svg"><img src="assets/fr/flow-fixed.svg" width="100%" alt="avec le certificat intermédiaire installé : iPhone, serveur, validation TLS, maillon trouvé, activé"></picture>

détails et codes d’erreur : [analyse technique](docs/fr/technical-analysis.md). résultats du serveur : [vérification de la chaîne](evidence/tls/server-chain-check.txt), [certificat du serveur](evidence/tls/server-leaf-certificate.txt), [certificat intermédiaire](evidence/tls/intermediate-certificate.txt).

### expérience contrôlée

<picture><source media="(max-width: 640px)" srcset="assets/fr/experiment-mobile.svg"><img src="assets/fr/experiment.svg" width="100%" alt="les requêtes ont échoué sans le certificat intermédiaire et réussi avec le certificat installé"></picture>

| condition | requêtes consignées | réponse |
|---|---|---|
| sans le certificat intermédiaire | échec dans tous les cas | `-1202` |
| avec le certificat installé | réussite dans tous les cas | HTTP `200` |

nous avons comparé les deux conditions à plusieurs reprises, mais l’échantillon est petit. l’échec est revenu lorsque le certificat était de nouveau absent. le certificat est la seule chose que nous avons modifiée volontairement. les conditions du côté du serveur échappaient à notre contrôle. les résultats proviennent de journaux non publiés; ce dépôt ne permet donc pas, à lui seul, de les confirmer. extraits abrégés : [échec](evidence/logs/tls-failure.log), [réussite](evidence/logs/entitlement-success.log).

### preuves CommCenter

`CommCenter` est le processus d’iOS qui gère les services du fournisseur.

```text
CommCenter: <context> Sending to Server Address: https://ses.videotron.com
CommCenter(Security): Trust evaluate failure: [leaf MissingIntermediate]
CommCenter(CFNetwork): Connection <n>: TLS Trust result -9807
CommCenter: <context> Response Status: '<private>', Result: 0 (<private>), Status: '-1' (<private>), ErrorCode: '-1202' (<private>)
```

avec le certificat intermédiaire installé :

```text
CommCenter(CFNetwork): Connection <n>: TLS Trust result 0
CommCenter: <context> Response Status: '<private>', Result: 1 (<private>), Status: '200' (<private>), ErrorCode: '0' (<private>)
CommCenter: <context> VoWiFi Entitlement:Allowed
```

`-9807` indique une chaîne de certificats non valide. `-1202` indique une erreur de certificat TLS : le certificat du serveur n’est pas considéré comme fiable. le texte « contact Fizz » est une [alerte générale d’iOS](docs/fr/technical-analysis.md#pourquoi-ios-affiche--contact-fizz-).

### enregistrement IMS et RCS

la ligne offrait [la voix et les SMS par IMS](evidence/screenshots/ims-status.png) sur le réseau LTE. une fois les appels Wi-Fi actifs, la voix IMS et RCS se sont enregistrés par Wi-Fi. l’enregistrement ne montre pas, à lui seul, que les appels ou les messages fonctionnent. les journaux d’enregistrement ne sont pas publiés. voir l’[analyse](docs/fr/technical-analysis.md#enregistrement-ims-et-rcs).

### vérification d’un appel

un appel sortant a été établi par Wi-Fi et le correspondant a décroché. il s’agit d’une validation partielle du service vocal. ni la qualité du son ni sa transmission dans les deux sens n’ont été vérifiées. le journal de l’appel n’est pas publié.

### outils de diagnostic

| outil | utilité | commande |
|---|---|---|
| [check-tls-chain.sh](tools/check-tls-chain.sh) | le serveur envoie-t-il lui-même une chaîne complète? | `tools/check-tls-chain.sh` |
| [verify-intermediate.sh](tools/verify-intermediate.sh) | le certificat inclus est-il authentique? | `tools/verify-intermediate.sh` |
| [filter-ios-log.py](tools/filter-ios-log.py) | extraire et masquer les événements d’activation | `tools/filter-ios-log.py --no-times capture.txt` |
| [ike-probe.py](tools/ike-probe.py) | la passerelle d’appel donne-t-elle une première réponse valide? | `tools/ike-probe.py` |

une vérification réussie ne décrit que le serveur qui a répondu. un ordinateur peut déjà avoir le certificat intermédiaire, et plusieurs serveurs peuvent partager un nom. `check-tls-chain.sh` détecte le premier cas. pour le second, relancez-le ou testez chaque serveur directement. [utilisation et codes de sortie](docs/fr/reproduction.md).

### correction recommandée du côté du serveur

nous suggérons de configurer chaque point de terminaison TLS du service pour qu’il envoie son certificat actuel, suivi du ou des certificats intermédiaires qui le relient à une racine publique. pour le certificat que nous avons observé, il s’agissait de `DigiCert Global G2 TLS RSA SHA256 2020 CA1`. si le certificat ou son émetteur a changé depuis, c’est la chaîne correspondante qui s’applique. le [rapport technique](docs/fr/vendor-report.md) décrit la reproduction, la correction et la validation.

### limites de la recherche

- un seul iPhone, une seule ligne et une seule version d’iOS. le nombre de personnes touchées est inconnu.
- une seule adresse publique de serveur, vérifiée à partir de plusieurs réseaux en décembre 2026. les serveurs individuels derrière cette adresse n’ont pas été identifiés.
- non testé : appels entrants, SMS, qualité des appels, mode avion, utilisation hors du Canada, appels d’urgence, Android.
- on ignore combien de temps les appels Wi-Fi continuent de fonctionner quand les demandes d’autorisation échouent.
- les journaux ne sont publiés que sous forme d’extraits abrégés et dépersonnalisés. voir [ce qui a été modifié](docs/fr/privacy.md).

### état de la divulgation

cette recherche décrit une configuration incomplète de la chaîne de certificats TLS, observée lors de nos tests, qui nuit à l’activation des appels Wi-Fi. il ne s’agit pas du signalement d’une faille de sécurité. un [rapport destiné au fournisseur](docs/fr/vendor-report.md) est prêt afin de faciliter une correction technique. ce dépôt ne consigne aucune réponse, confirmation ou correction.

### attribution

ce problème a été étudié et documenté de façon indépendante par [mothvarya](https://github.com/mothvarya). si cette recherche aide à le corriger, une mention du travail d’origine dans toute communication publique à ce sujet serait appréciée.

### index complet du dépôt

| document | sujet |
|---|---|
| [FAQ](docs/fr/faq.md) | réponses courtes |
| [vérification du certificat](docs/fr/certificate-verification.md) | empreinte et vérifications cryptographiques |
| [analyse technique](docs/fr/technical-analysis.md) | cause, codes, expérience, enregistrement, appel |
| [enquête](docs/fr/investigation.md) | méthode, hypothèses et corrections |
| [reproduction et outils](docs/fr/reproduction.md) | commandes, codes de sortie, tests |
| [rapport technique](docs/fr/vendor-report.md) | correction du côté du serveur |
| [vie privée](docs/fr/privacy.md) | ce qui a été modifié dans les preuves |
| [guide des preuves](evidence/README.fr.md) | sources et masquage |
| [tous les fichiers](docs/fr/repository-index.md) | index complet |

Le code d’origine est offert sous [licence MIT](LICENSE). Les textes et les illustrations d’origine, © 2026 mothvarya, sont offerts sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) : vous pouvez les partager et les adapter à condition de citer mothvarya, de fournir un lien vers la licence et d’indiquer les modifications. Le certificat DigiCert, les captures des pages d’iOS et de Fizz, les messages des journaux d’iOS et les marques de commerce appartiennent à leurs propriétaires. Questions de sécurité ou de renseignements personnels : [SECURITY.md](SECURITY.md).

<div align="center">

[English](README.md) | **Français**

</div>

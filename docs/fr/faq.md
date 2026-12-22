<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../faq.md) | **Français**</sub>

# foire aux questions

## pourquoi mon iPhone affiche-t-il « To allow Wi-Fi calling on this account, contact Fizz »?

dans nos journaux, iOS affichait ce message quand il n’avait pas d’autorisation pour les appels Wi-Fi sur la ligne. le message n’en donne pas la raison. dans ce cas, l’iPhone ne pouvait pas établir de connexion sécurisée avec `ses.videotron.com`. il n’a donc reçu aucune réponse.

## est-ce la raison pour laquelle les appels Wi-Fi Fizz ne fonctionnent pas sur mon iPhone?

c’est possible. commencez par la section [« est-ce votre cas? »](../../README.fr.md#est-ce-votre-cas). une [vérification du serveur](reproduction.md#vérification-du-serveur) montre ce que le serveur envoie. avec un ordinateur, le [journal de l’iPhone](reproduction.md#journal-de-liphone) peut montrer ce qui s’est passé sur votre téléphone : cherchez `MissingIntermediate` suivi de `-1202`. une autre erreur laisse supposer un autre problème.

## l’activation des appels Wi-Fi a échoué. dois-je installer le certificat tout de suite?

non. vérifiez d’abord si les appels Wi-Fi fonctionnent maintenant et si le serveur envoie toujours une chaîne incomplète. la solution temporaire ne vise que ce problème de certificat précis.

## est-il sécuritaire d’installer le certificat?

nous ne pouvons pas donner de garantie absolue. c’est un certificat intermédiaire public de DigiCert, signé par une racine qu’iOS reconnaît déjà, et nous l’avons testé sur un seul iPhone. si vous l’installez, téléchargez-le uniquement chez DigiCert, vérifiez le nom et n’activez pas la confiance totale. [lire les précautions](../../README.fr.md#le-certificat-est-il-sûr).

## puis-je vérifier l’authenticité du certificat sur mon iPhone?

en partie seulement. vous pouvez vérifier l’adresse Web, le nom du certificat et l’émetteur. une vérification complète consiste à comparer l’[empreinte SHA-256](certificate-verification.md) sur un ordinateur.

## ai-je besoin d’un ordinateur?

pas pour installer le certificat ni pour activer les appels Wi-Fi. il en faut un pour comparer l’empreinte, lire le journal de l’iPhone ou exécuter les scripts de ce dépôt.

## réinstaller la carte eSIM ou réinitialiser les réglages réseau peut-il aider?

ni l’un ni l’autre n’ajoute le certificat manquant. nous ne nous attendons donc pas à ce que cela règle cette erreur précise. nous ne l’avons pas testé. ne supprimez pas une carte eSIM sans savoir comment la récupérer.

## puis-je supprimer le certificat après l’activation?

nous suggérons de le garder jusqu’à ce que le serveur envoie une chaîne complète. sans lui, [les nouvelles requêtes consignées ont échoué](technical-analysis.md#lexpérience). les appels Wi-Fi n’ont pas cessé immédiatement lors de notre test, mais nous ignorons combien de temps cela dure.

## un RPV (VPN) cause-t-il cette erreur?

pas dans notre cas. l’[erreur](../../evidence/logs/tls-failure.log) était la même avec et sans RPV.

## qu’est-ce que ses.videotron.com?

c’est le serveur d’autorisation (entitlement) indiqué dans les réglages d’Apple pour Fizz. l’iPhone lui demande si une ligne peut utiliser les appels Wi-Fi et RCS.

## que signifie NSURLErrorDomain -1202?

c’est le code d’Apple pour un certificat de serveur qui n’est pas considéré comme fiable. ici, le certificat du serveur était valide et correspondait à son nom, mais il manquait celui qui le relie à une racine de confiance.

## pourquoi les appels Wi-Fi fonctionnent-ils sur d’autres iPhone?

nous l’ignorons. une explication possible est que ces téléphones ont déjà une copie du certificat intermédiaire. nous ne l’avons pas testée.

## les téléphones Android sont-ils touchés?

nous n’avons pas testé Android.

## les appels fonctionnent-ils avec la solution temporaire?

lors de notre test, un appel sortant a été établi par Wi-Fi et le correspondant a décroché. c’est une validation partielle du service vocal. la qualité du son, sa transmission dans les deux sens, les appels entrants, les SMS, les appels d’urgence et l’utilisation hors du Canada n’ont pas été testés.

## le serveur a-t-il été corrigé?

ce dépôt ne consigne aucune correction. lors de notre dernière vérification, en décembre 2026, la seule adresse publique que nous avons jointe envoyait une chaîne incomplète. la situation a pu changer. le fait que les appels Wi-Fi fonctionnent sur un téléphone ne montre pas que le serveur a été corrigé. voir [le problème est-il déjà corrigé?](../../README.fr.md#le-problème-est-il-déjà-corrigé) pour les vérifications à faire.

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

précédent : [vie privée](privacy.md) · [retour au README](../../README.fr.md)

</div>

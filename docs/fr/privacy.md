<sub>[guide et aperçu](../../README.fr.md) · [index du dépôt](repository-index.md) · [preuves](../../evidence/README.fr.md) · [English](../privacy.md) | **Français**</sub>

# vie privée et traitement des données

les preuves ont été réduites pour protéger la personne dont le téléphone a été étudié. les lignes de journal publiées sont des extraits abrégés et dépersonnalisés. les résultats et le texte des messages ont été conservés.

## ce qui a été modifié

| donnée | changement |
|---|---|
| heures et intervalles | supprimés, qu’ils soient absolus ou relatifs |
| suite des événements | réduite à la comparaison de deux conditions |
| requêtes individuelles et nombres exacts | non publiés; résultats décrits en mots |
| journaux d’enregistrement et d’appel | non publiés |
| appareil et version d’iOS | décrits en termes généraux |
| numéros de téléphone, identifiants de carte SIM, d’appareil, d’appel et de session | supprimés |
| numéros de connexion, de processus et de contexte | supprimés ou remplacés |
| adresses et interfaces réseau | retirées des journaux |
| captures d’écran | recadrées pour retirer les détails inutiles; métadonnées supprimées |

## effet sur les preuves

les extraits montrent les messages, et non un relevé complet. ils ne prouvent ni le nombre ni l’ordre des requêtes. ces résultats proviennent de journaux non publiés; ce dépôt ne permet donc pas, à lui seul, de les confirmer. tout le monde peut toutefois refaire la vérification du serveur.

`<private>` a été écrit par iOS. `<n>`, `<context>` et `<uuid>` sont les nôtres.

## limites de la dépersonnalisation

retirer des détails réduit le risque d’identification, sans l’éliminer. un fournisseur a ses propres dossiers sur ses serveurs, les comptes et les appels. le sujet, les résultats décrits et la date de publication peuvent encore suffire à orienter vers une ligne. ces preuves ne doivent pas être considérées comme anonymes.

si vous partagez vos journaux, retirez les heures en plus des identifiants. `tools/filter-ios-log.py --no-times` peut vous aider, mais relisez toujours le résultat.

si vous trouvez des renseignements personnels ici, suivez [SECURITY.md](../../SECURITY.md).

<p align="center"><img src="../../assets/divider.svg" alt=""></p>

<div align="center">

précédent : [rapport technique](vendor-report.md) · [retour au README](../../README.fr.md) · suivant : [FAQ](faq.md)

</div>

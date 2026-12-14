# DetectArtifacts — Plan d’exclusion automatique des canaux EEG

**Statut : proposition du 14 décembre 2026.** Les changements décrits ci-dessous
restent à implémenter et à valider. Ce document distingue le comportement
observé du comportement souhaité.

## Problème observé

Dans un exemple où T6 satisfait au critère d’exclusion, le rapport de cohorte
indique `channel_excluded = True`. Les artéfacts individuels de T6 apparaissent
encore dans le rapport détaillé et dans les annotations. L’annotation
`art_snooz_channel` n’a pas été retrouvée lors de la consultation du fichier.

Le graphe actuel ajoute les exclusions aux détections individuelles avec
`EventCombine` en mode `append`. Cela explique la présence des artéfacts
individuels, mais **pas l’absence apparente de l’annotation d’exclusion**.
Les tests avec un gestionnaire de fichiers simulé ne suffisent pas à confirmer
la persistance de cette annotation après réouverture d’un EDF.

## Comportement proposé

Quand *Automatically exclude* est activé, calculer les statistiques **avant**
de filtrer les sorties. Un canal satisfait au critère si le pourcentage
d’artéfacts atteint ou dépasse le seuil (10 % par défaut) pour au moins un
stade sélectionné, sur l’ensemble du temps analysé de ce stade **ou** dans
au moins un cycle sélectionné. Sans cycle sélectionné, utiliser uniquement
les totaux par stade. Ignorer les périodes sans temps analysable.

| Sortie | Canal exclu lors de cette analyse | Canal non exclu |
|---|---|---|
| Rapport de cohorte | Conserver la ligne, les paramètres, les statistiques originales et la décision | Conserver les statistiques et la décision |
| Rapport détaillé | Retirer les artéfacts individuels, sans ajouter le marqueur d’exclusion | Conserver les artéfacts individuels |
| Annotations | Remplacer les détections individuelles du canal par un seul marqueur couvrant tout son signal | Conserver les détections individuelles |

Utiliser `art_snooz_channel` comme groupe **et** comme nom. La durée va du
début du premier segment à la fin du dernier segment du canal, et non aux
seules périodes ayant déclenché l’exclusion. Ne pas supprimer le signal EEG
ni les annotations étrangères à cette détection. Si l’option est désactivée,
ne pas filtrer les détections ni créer de nouvelle exclusion.

## Exécutions successives

Conserver les exclusions existantes sans les dupliquer. Leur présence seule
ne doit pas empêcher une réévaluation : l’utilisateur choisit de les appliquer
en sélectionnant `art_snooz_channel` dans *Non valid events*. La suppression
d’une exclusion antérieure reste une action manuelle dans *Edit Annotations*.

Proposition pour distinguer l’historique de la décision courante :

- `channel_previously_excluded` (nouvelle colonne) : `True` si les annotations
  d’exclusion présentes à l’entrée couvrent déjà tout le canal, sinon `False`.
  Calculer cet état avant d’ajouter les nouvelles annotations.
- `channel_excluded` (colonne existante) : `True` si le critère est atteint,
  `False` s’il a pu être évalué sans être atteint, vide si l’option est
  désactivée **ou si aucune période retenue n’est analysable**. Ce dernier
  cas est un changement proposé par rapport au `False` actuel.

Exemple fictif pour T6, seuil de 10 %, stade N2, cycles 1 et 2 :

| Exécution | Exclusion préalable | Temps analysé en N2 | Artéfacts en N2 | Décision courante |
|---|---|---|---|---|
| Première détection | `False` | 1 000 s | 23 % | `True` |
| Nouvelle détection avec le marqueur sélectionné comme non valide | `True` | 0 s | vide | vide |
| Réévaluation sans appliquer le marqueur, seuil non atteint dans les cycles ni au total | `True` | 1 000 s | 4 % | `False` |

Dans le dernier cas, `False` décrit la nouvelle analyse et ne révoque pas
l’annotation antérieure. Avant intégration, confirmer si les artéfacts
individuels de cette réévaluation doivent être écrits malgré le marqueur conservé.

## Modifications à réaliser

1. **Reproduire le cas EDF.** Suivre le marqueur depuis la sortie de
   [ArtifactDetails](./modules/CEAMSModules/ArtifactDetails/ArtifactDetails.py)
   jusqu’à l’entrée de [PSGWriter](./modules/CEAMSModules/PSGWriter/PSGWriter.py),
   puis vérifier son groupe, son nom, son canal, son début et sa durée après
   sauvegarde et réouverture. Distinguer un problème de création, de
   transmission, d’écriture ou d’affichage avant de modifier le lecteur.
2. **Centraliser la décision** dans [ChannelExclusion](./modules/CEAMSModules/ArtifactDetails/ChannelExclusion.py).
   Distinguer les canaux satisfaisant au critère des annotations à écrire :
   un canal déjà couvert peut satisfaire au critère sans nécessiter de
   nouvelle annotation. Réutiliser la même décision pour les deux filtrages.
3. **Filtrer le rapport détaillé** dans [ArtifactDetails](./modules/CEAMSModules/ArtifactDetails/ArtifactDetails.py)
   après le calcul complet de la cohorte. Préserver les colonnes et écrire
   l’en-tête même si toutes les détections sont retirées.
4. **Adapter le flux d’annotations** dans [DetectArtifacts.json](./tools/CEAMSTools/DetectArtifacts/DetectArtifacts.json).
   Le premier flux de `EventCombine` reçoit actuellement les détections non
   filtrées. Transmettre uniquement les détections retenues et les marqueurs
   nécessaires, sans modifier le comportement général de `append`. Préserver
   le chemin sans rapports lorsque `ArtifactDetails` est désactivé. Vérifier
   également les processus sauvegardés avec l’ancien graphe.
5. **Gérer le remplacement des anciennes détections.** `PSGWriter` remplace
   les couples groupe/nom présents dans les nouveaux événements. Si tous les
   artéfacts d’un couple disparaissent après filtrage, traiter explicitement
   les anciennes détections de cette exécution qui resteraient dans le fichier.
   Préserver les annotations hors périmètre, y compris celles des autres canaux.
6. **Documenter les colonnes** dans [ArtifactDetailsDoc](./modules/CEAMSModules/ArtifactDetails/ArtifactDetailsDoc.py)
   et le fichier `_info.tsv`. Conserver `channel_exclusion_enabled`,
   `channel_exclusion_threshold_percent`, `channel_exclusion_stages` et
   `channel_exclusion_cycles`. Prévoir un nouveau fichier de cohorte si
   l’ajout d’une colonne rend l’ancien en-tête incompatible.

## Validation prévue

Compléter [les tests existants](./tests/test_artifact_details.py) et effectuer
un essai sur une copie anonymisée d’un EDF, jamais sur l’original.

- [ ] Vérifier 9,9 %, 10 % et 10,1 %, un dépassement limité à un cycle
      sélectionné, un stade non sélectionné et une sélection de cycles vide.
- [ ] Comparer la cohorte avant et après filtrage : mêmes statistiques pour
      T6 et les canaux conservés, y compris les mesures d’amplitude et de durée.
- [ ] Vérifier que T6 disparaît du détail et qu’un seul marqueur complet est
      relu pour T6, sans artéfact individuel résiduel de la détection.
- [ ] Tester tous les canaux exclus, aucun canal exclu, l’option désactivée
      et les rapports désactivés.
- [ ] Réexécuter avec et sans sélection du marqueur dans *Non valid events*.
      Vérifier l’absence de doublons, la distinction entre zéro et absence
      de données et la conservation des annotations non concernées.

# DetectArtifacts — Plan d’exclusion automatique des canaux EEG

**Statut : intégré localement le 14 décembre 2026.** Le cas original reste à confirmer
sur une copie anonymisée. Pour les nouvelles analyses, choisir un nouveau
TSV de cohorte : son en-tête inclut désormais `channel_previously_excluded`.

## Problème observé

Dans un exemple où T6 satisfait au critère d’exclusion, le rapport de cohorte
indique `channel_excluded = True`. Les artéfacts individuels de T6 apparaissent
encore dans le rapport détaillé et dans les annotations. L’annotation
`art_snooz_channel` n’a pas été retrouvée lors de la consultation du fichier.

Le graphe initial ajoutait les exclusions aux détections individuelles avec
`EventCombine` en mode `append`. Cela explique la présence des artéfacts
individuels, mais **pas l’absence apparente de l’annotation d’exclusion**.
Les tests avec un gestionnaire de fichiers simulé ne suffisent pas à confirmer
la persistance de cette annotation après réouverture d’un EDF.

## Comportement retenu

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

**`channel_previously_excluded = True` ne signifie pas que le canal a été
écarté de l’analyse en cours.** DetectArtifacts lit toutes les annotations
du fichier, y compris celles que l’utilisateur n’a pas sélectionnées dans
*Non valid events*. Il peut ainsi signaler et préserver les exclusions
antérieures sans créer de doublons.

La sélection dans *Non valid events* détermine quelles annotations servent
à retirer des périodes de l’analyse, et non quelles annotations sont lues :

- **Marqueur sélectionné** : les périodes couvertes par `art_snooz_channel`
  sont retirées de l’analyse. Si le marqueur couvre tout le signal, il ne
  reste aucune donnée pour prendre une nouvelle décision.
- **Marqueur non sélectionné** : le marqueur ne retire aucune période.
  Le canal est réévalué sur les données disponibles. Si l’exclusion automatique
  est activée, le canal peut atteindre de nouveau le seuil indépendamment
  du marqueur existant.

Désélectionner le marqueur ne le supprime pas du fichier. Pour le supprimer,
utiliser *Edit Annotations*.

Deux colonnes distinguent l’historique de la décision courante :

- `channel_previously_excluded` : `True` si le canal porte déjà le marqueur
  réservé `art_snooz_channel` (groupe et nom), quelle que soit sa durée.
  Les artéfacts individuels ne comptent pas comme des exclusions de canal.
  Calculer cet état avant d’ajouter les nouvelles annotations.
- `channel_excluded` (colonne existante) : `True` si le critère est atteint,
  `False` s’il a pu être évalué sans être atteint, vide si l’option est
  désactivée **ou si aucune période retenue n’est analysable**.

Exemple fictif pour T6, seuil de 10 %, stade N2, cycles 1 et 2 :

| Exécution | `channel_previously_excluded` | Temps analysé en N2 | Artéfacts en N2 | `channel_excluded` |
|---|---|---|---|---|
| Première détection | `False` | 1 000 s | 23 % | `True` |
| Nouvelle détection avec le marqueur sélectionné comme non valide | `True` | 0 s | vide | vide |
| Réévaluation sans appliquer le marqueur, seuil atteint de nouveau | `True` | 1 000 s | 23 % | `True` |
| Réévaluation sans appliquer le marqueur, seuil non atteint dans les cycles ni au total | `True` | 1 000 s | 4 % | `False` |

Lorsque les deux colonnes valent `True`, le premier `True` décrit le fichier
avant l’analyse et le second indique que les statistiques de cette analyse
justifient à nouveau l’exclusion. Aucun marqueur supplémentaire n’est créé.

Dans le dernier cas, `False` décrit la nouvelle analyse et ne révoque pas
l’annotation antérieure. Les artéfacts individuels de cette réévaluation
sont écrits dans le détail et les annotations malgré le marqueur conservé.

## Mise en œuvre

Dans [DetectArtifacts.json](./tools/CEAMSTools/DetectArtifacts/DetectArtifacts.json),
`EventsSplitter` alimente `ArtifactDetails`, qui expose trois sorties explicites :

- `filtered_artifact_events` et `channel_exclusion_events` alimentent les
  deux entrées de `EventCombine` en mode `append`.
- `events_to_remove` alimente directement `PSGWriter` pour les couples
  groupe/nom qui disparaissent complètement après filtrage.

Les deux modules génériques restent inchangés. Sans rapport, `ArtifactDetails`
reste actif et transmet directement les détections, sans calculer de statistiques.
Seul le calcul des cycles est alors désactivé. Les processus de développement
créés avant le changement de graphe doivent être recréés. Les anciens espaces
de travail restent associés à leurs versions de paquets respectives.

## Plan de référence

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
   Transmettre uniquement les détections retenues et les marqueurs
   nécessaires, sans modifier le comportement général de `append`. Préserver
   le chemin sans rapports.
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

Les [tests automatisés](./tests/test_artifact_details.py) sont complétés par
un essai sur EDF synthétique. Les deux écritures suivies de réouvertures ont
donné un seul `art_snooz_channel` sur T6, de 0 à 100 s. Pour un EDF, le
lecteur Snooz enregistre les annotations dans le fichier associé `.tsv`
ou `.txt`, avec le suffixe `@@T6` sur le nom avant relecture.

- [x] Vérifier 9,9 %, 10 % et 10,1 %, un dépassement limité à un cycle
      sélectionné, un stade non sélectionné et une sélection de cycles vide.
- [x] Comparer la cohorte avant et après filtrage : mêmes statistiques pour
      T6 et les canaux conservés, y compris les mesures d’amplitude et de durée.
- [x] Vérifier que T6 disparaît du détail et qu’un seul marqueur complet est
      relu pour T6, sans artéfact individuel résiduel de la détection.
- [x] Tester tous les canaux exclus, aucun canal exclu, l’option désactivée
      et les rapports désactivés.
- [x] Réexécuter avec et sans sélection du marqueur dans *Non valid events*.
      Vérifier l’absence de doublons, la distinction entre zéro et absence
      de données et la conservation des annotations non concernées.
- [ ] Confirmer le résultat sur une copie anonymisée de l’enregistrement
      d’origine et de son fichier d’annotations, jamais sur les originaux.
- [ ] Valider manuellement DetectArtifacts sur une copie anonymisée d’un
      **enregistrement Natus comportant des discontinuités**. Vérifier que
      les interruptions ne comptent pas dans le temps analysé et qu’après
      réouverture, une seule annotation `art_snooz_channel` couvre le canal
      exclu du début du premier segment à la fin du dernier.

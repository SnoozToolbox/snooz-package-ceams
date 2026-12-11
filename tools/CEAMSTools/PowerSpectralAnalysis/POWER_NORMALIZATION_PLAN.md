# Plan : normalisation de la puissance spectrale

## Objectif

Permettre de choisir la normalisation spectrale dans « Analyze EEG Spectral Power », tout en conservant le comportement RMS utilisé pour les comparaisons avec le logiciel legacy. Le choix doit être identifiable dans les rapports afin que « Review EEG Spectral Power » applique la bonne interprétation.

## Décisions retenues

- Hann reste la fenêtre utilisée; elle ne devient pas un réglage utilisateur.
- Le zero padding reste désactivé (`false`); il ne devient pas un réglage utilisateur.
- Seule la normalisation est modifiable.
- RMS est le choix par défaut afin de préserver les valeurs legacy.
- L’autre choix produit une puissance intégrée.

La normalisation règle l’échelle de chaque bin FFT. L’intégration d’une bande reste l’addition des puissances de ses bins dans PSACompilation; cette somme ne doit pas être dupliquée ou supprimée.

## Modifications prévues

1. Ajouter dans Spectral Settings un choix clair entre RMS (legacy) et puissance intégrée. Afficher les unités correspondantes sans exposer la fenêtre ni le zero padding comme réglages.
2. Propager la normalisation choisie à chaque chemin de calcul pris en charge. Vérifier les chemins standard, événementiel, FOOOF et IRASA; ne pas présenter le choix comme universel tant que chaque chemin n’a pas été vérifié.
3. Enregistrer dans chaque rapport la normalisation utilisée. Inclure également les paramètres fixes et les informations FFT nécessaires à l’interprétation, notamment Hann et zero padding désactivé. Mettre à jour la documentation du format de rapport.
4. Adapter Review pour lire les métadonnées par rapport d’entrée. Pour Hann/RMS, convertir la puissance absolue RMS en puissance intégrée avec le facteur 2/3; pour une entrée déjà intégrée, ne pas appliquer de correction supplémentaire. Conserver les puissances relatives inchangées lorsque le même facteur s’applique au numérateur et au dénominateur, ainsi que le clean report.
5. Définir le traitement des anciens rapports sans métadonnées. Ils ne permettent pas de connaître avec certitude la normalisation utilisée. Toute hypothèse de compatibilité doit être signalée plutôt qu’appliquée silencieusement.
6. Aligner les unités affichées dans les rapports et les graphiques sur la normalisation. Réserver µV²/Hz aux valeurs réellement exprimées comme densité spectrale.

## Vérifications et tests

### État des sections 1 et 2

Le choix « Root Mean Square / Spectrum (CEAMS-legacy) », par défaut, / Integrated power est affiché dans Spectral Settings.
Il est transmis aux entrées `norm` des deux STFT (standard/FOOOF et événementiel) et d'IRASAYASA lors de Run ou Save.
La restauration de l'interface utilise le paramètre du STFT standard; les anciens workspaces IRASA sans `norm` conservent RMS.
La fenêtre et le zero padding ne sont pas exposés comme réglages.

- Standard et événementiel : la normalisation existante de STFT est utilisée, puis les bins sont additionnés sans correction supplémentaire.
- FOOOF : le spectre normalisé est fourni à l'ajustement; la composante apériodique suit cette échelle. La sortie rythmique actuelle, `10**peak_fit`, est un rapport sans unité et reste inchangée.
- IRASA : Welch utilise déjà `scaling='spectrum'` (échelle RMS). Le mode intégré convertit la puissance apériodique selon les gains de la fenêtre et le nombre effectif de points FFT. Le rapport rythmique `(aperiodic + periodic) / aperiodic` reste inchangé.
- La grille FFT interne existante d'IRASA (`next_fast_len`) est conservée pour ne pas modifier les résultats legacy. Elle peut inclure du padding; la conversion tient compte de cette grille. L'hypothèse « zero padding désactivé » devra donc être distinguée par chemin lors des métadonnées (section 3).
- Les tests ciblés couvrent la propagation UI, la restauration, les sommes standard/événementielles, les ajustements FOOOF et la conversion IRASA (dont les fenêtres NaN et une taille FFT non rapide).

### État de la section 3 : normalisation et fenêtre

STFT et IRASA incluent `norm` et `window_name` dans chaque dictionnaire spectral. Les compilateurs les lisent sans nouveau port d'entrée et les écrivent sur chaque ligne des rapports standard, événementiels et FOOOF/IRASA (périodique et apériodique) :

- `fft_normalization` : `rms` (RMS / Spectrum) ou `integrate` (puissance intégrée par bin) pour les choix proposés par l'outil. STFT peut aussi fournir `noise` ou `no` dans un autre processus.
- `fft_window` : la définition de fenêtre réellement utilisée, par exemple `hann` ou `hamming`; les fenêtres paramétrées conservent leurs paramètres.
- Ces champs décrivent le spectre source; les sorties rythmiques FOOOF/IRASA restent des rapports sans unité.
- Une métadonnée absente des spectres d'entrée est indiquée `unknown`, sans supposer RMS ou Hann. Des métadonnées différentes au sein d'un même canal de l'enregistrement sont refusées avant l'export.
- Les fichiers `_info.tsv` décrivent ces colonnes. L'ajout à un fichier dont les colonnes diffèrent est refusé avec une demande de nouveau nom de sortie; aucun ancien rapport n'est réécrit.

Les autres informations FFT de la section 3 (padding et grille effective) restent à intégrer. Les sections 4 à 6 restent également à faire : Review applique toujours sa correction historique. Ne pas faire traiter un rapport Integrated power par cette correction RMS, sous peine de le corriger une seconde fois.

### Tests prévus pour la suite

- Vérifier sur un signal synthétique que, pour Hann, les valeurs intégrées correspondent aux valeurs RMS multipliées par 2/3.
- Vérifier que le choix RMS conserve les résultats legacy et que le mode intégré n’est pas corrigé une seconde fois dans Review.
- Vérifier les métadonnées exportées, les entrées de normalisations différentes, les anciens rapports sans métadonnées, les puissances relatives et la copie du clean report.
- Vérifier les unités et les libellés de graphiques pour chaque mode.
- Vérifier séparément les chemins FOOOF et IRASA avant de déclarer leur prise en charge.

## Hors portée

Ne pas modifier la fenêtre Hann ni activer le zero padding. Ne pas ajouter de choix utilisateur pour ces paramètres.

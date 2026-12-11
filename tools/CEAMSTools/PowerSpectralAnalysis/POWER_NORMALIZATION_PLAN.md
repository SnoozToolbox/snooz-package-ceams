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

### État de la première section (aperçu UI)

Le choix RMS (par défaut) / Integrated power et les unités sont affichés dans Spectral Settings.
Ce choix reste local à l'interface : il n'est ni enregistré ni transmis aux modules.
Une note visible le précise. La fenêtre et le zero padding ne sont pas exposés comme réglages.

- Vérifier sur un signal synthétique que, pour Hann, les valeurs intégrées correspondent aux valeurs RMS multipliées par 2/3.
- Vérifier que le choix RMS conserve les résultats legacy et que le mode intégré n’est pas corrigé une seconde fois dans Review.
- Vérifier les métadonnées exportées, les entrées de normalisations différentes, les anciens rapports sans métadonnées, les puissances relatives et la copie du clean report.
- Vérifier les unités et les libellés de graphiques pour chaque mode.
- Vérifier séparément les chemins FOOOF et IRASA avant de déclarer leur prise en charge.

## Hors portée

Ne pas modifier la fenêtre Hann ni activer le zero padding. Ne pas ajouter de choix utilisateur pour ces paramètres.

# Contexte et objectifs du projet

## 1. Contexte

La circulation routière dans une grande métropole comme Paris est soumise à de nombreux facteurs : intensité du trafic, caractéristiques du réseau viaire, chantiers, accidents, fermetures et autres événements de circulation.

Les données ouvertes de la Ville de Paris permettent d'observer une partie de ces phénomènes à partir de mesures de circulation et de données géographiques décrivant le réseau routier et les perturbations urbaines.

Le projet **« Analyse et modélisation du trafic routier à Paris à partir des données de circulation et des perturbations urbaines »** vise à construire un observatoire analytique de la mobilité urbaine. Il combine les compétences de Data Engineering, Big Data, Business Intelligence et géomatique.

Le projet s'appuie sur cinq jeux de données issus de Paris Open Data. Les données de circulation représentent le volume principal, avec **29 190 336 mesures horaires** dans le périmètre traité, couvrant la période du **1er octobre 2025 au 27 novembre 2026** selon le bilan technique établi le 3 décembre 2026.

## 2. Problématique

Comment exploiter un volume important de mesures de circulation, les relier aux tronçons routiers et aux perturbations urbaines, puis restituer les résultats sous une forme analytique et géographique permettant de mieux comprendre les dynamiques du trafic à Paris ?

Le projet étudie notamment les relations spatiales et temporelles entre :
- les mesures horaires de circulation ;
- les tronçons du réseau routier ;
- les emprises de chantiers à Paris ;
- les chantiers identifiés comme perturbants ;
- les événements de circulation.

**Précaution d'interprétation :** une association spatiale et temporelle entre une mesure et une perturbation ne démontre pas à elle seule une relation de causalité ni un effet direct sur la congestion.

## 3. Objectifs

### Objectif général

Mettre en place une chaîne de traitement Big Data et un modèle analytique géospatial permettant d'explorer les données de circulation parisiennes et leurs associations avec les perturbations urbaines.

### Objectifs opérationnels

1. Collecter cinq jeux de données ouverts via les API Paris Open Data.
2. Organiser le stockage selon la nature et le volume des données.
3. Nettoyer, contrôler et préparer les données avec Python et PySpark.
4. Normaliser les géométries et réaliser des rapprochements spatiaux et temporels.
5. Construire un modèle dimensionnel composé d'une table de faits, de cinq dimensions et de trois tables de liaison.
6. Exporter le modèle au format Parquet, l'intégrer dans Databricks et créer les tables Delta.
7. Connecter Power BI à Databricks et construire les tableaux de bord.
8. Compléter l'exploitation par des analyses et des cartographies SIG avec Folium et QGIS.
9. Documenter les résultats, les limites méthodologiques et l'architecture.

## 4. Périmètre des données

| Jeu de données | Rôle dans le projet | Volume rapporté |
|---|---|---:|
| `referentiel-comptages-routiers` | Référentiel des tronçons routiers et de leurs géométries | 3 348 tronçons |
| `comptages-routiers-permanents` | Mesures horaires de débit, densité et état du trafic | 29 190 336 mesures |
| `circulation_evenement` | Événements pouvant perturber la circulation | 99 enregistrements |
| `chantiers-perturbants` | Chantiers susceptibles de perturber certains axes | 87 enregistrements |
| `chantiers-a-paris` | Emprises géographiques des chantiers parisiens | 5 602 emprises |

Les volumes ci-dessus correspondent au bilan technique de préparation et d'injection daté du 3 décembre 2026. Ils sont à distinguer d'éventuelles actualisations ultérieures des sources.

## 5. Axes d'analyse

Les analyses sont organisées en plusieurs axes complémentaires. Les opérations de préparation et les associations spatiales/temporelles décrites dans les sections 5.1 à 5.3 ont déjà été réalisées. Les analyses complémentaires de valorisation SIG sont à finaliser ou à confirmer.

### 5.1 Analyse descriptive du trafic

Objectif : décrire les caractéristiques générales des mesures de circulation.

Pistes d'analyse :
- étudier la distribution des états du trafic ;
- analyser le débit et la densité sur les observations renseignées ;
- étudier les variations horaires, journalières et mensuelles ;
- identifier les tronçons présentant un volume important de mesures ;
- analyser les valeurs manquantes et leur répartition.

Les valeurs manquantes de débit (`q`) et de densité (`k`) doivent rester distinguées d'une valeur égale à zéro.

### 5.2 Analyse temporelle

Objectif : observer les variations de circulation selon les périodes.

Pistes d'analyse :
- comparer les profils horaires ;
- étudier les différences entre jours et périodes ;
- rechercher des plages horaires où les états de circulation dégradés sont plus présents ;
- examiner les évolutions sur la période couverte par les données.

Les comparaisons devront tenir compte de la disponibilité des mesures et des champs renseignés.

### 5.3 Analyse des associations avec les perturbations

Objectif : caractériser les associations entre les mesures de trafic et les perturbations urbaines.

Les rapprochements spatiaux et temporels ont déjà produit les volumes d'associations suivants :

| Type de perturbation | Associations mesure / perturbation |
|---|---:|
| Chantiers à Paris | 852 867 |
| Chantiers perturbants | 225 476 |
| Événements de circulation | 195 288 |

Analyses complémentaires envisageables :
- identifier les tronçons associés à plusieurs perturbations ;
- comparer les états de circulation des mesures associées aux perturbations et des autres mesures, sous réserve de comparabilité ;
- examiner les périodes d'activité des chantiers et événements ;
- décrire les associations par type de perturbation, période et zone géographique.

Ces résultats décrivent des associations, pas une preuve d'impact causal.

### 5.4 Analyse géographique et SIG

Objectif : représenter la distribution spatiale du trafic et des perturbations dans Paris.

Travaux prévus ou à confirmer :
- représenter les tronçons routiers et les indicateurs agrégés ;
- cartographier les emprises de chantiers et les événements ;
- identifier les zones et tronçons les plus concernés par les associations ;
- construire une carte interactive avec Python et Folium ;
- réaliser des cartes thématiques et analyses spatiales complémentaires dans QGIS.

Les calculs métriques du projet ont utilisé le système Lambert 93 (EPSG:2154). Le système de coordonnées doit être vérifié lors de l'import de chaque couche dans les outils SIG.

### 5.5 Analyse décisionnelle avec Power BI

La connexion de Power BI à Databricks et la réalisation des dashboards sont terminées selon l'avancement confirmé du projet.

La page Power BI du dépôt pourra préciser les indicateurs effectivement présents dans les dashboards, leurs définitions, les filtres disponibles et les règles d'agrégation. Les KPI détaillés ne sont pas inventoriés ici faute de spécification complète dans le bilan technique.

## 6. Architecture et technologies

| Étape | Technologies | Rôle |
|---|---|---|
| Sources | Paris Open Data API | Collecte des cinq jeux de données |
| Extraction et stockage | Python, MongoDB Atlas, Google Drive, Parquet | Extraction et séparation des données descriptives et volumineuses |
| Traitement | Google Colab, PySpark, PyArrow, Shapely, STRtree | Nettoyage, enrichissement et jointures spatiales/temporelles |
| Données transformées | Parquet | Stockage du modèle dimensionnel |
| Intégration | Databricks, Delta Lake | Création et mise à disposition des neuf tables Delta |
| Exploitation | Power BI, Folium, QGIS | Dashboards, cartographie et analyses SIG |

Pour le détail, consulter [Architecture technique](architecture.md), [Modèle dimensionnel](data_model.md) et [Méthodologie et limites](methodology.md).

## 7. Résultats déjà obtenus

- Cinq jeux de données Paris Open Data collectés.
- Quatre collections alimentées dans MongoDB Atlas.
- 29 190 336 mesures de circulation préparées.
- Contrôles qualité réalisés.
- Géométries normalisées et rapprochements spatiaux/temporels réalisés.
- Modèle dimensionnel de neuf tables construit.
- Neuf tables exportées et validées au format Parquet.
- Import des fichiers Parquet dans Databricks et création des tables Delta.
- Connexion de Power BI à Databricks et dashboards réalisés.

## 8. Limites et précautions

- Les mesures manquantes de `q` et `k` ne doivent pas être remplacées par zéro.
- 38 tronçons présents dans les mesures n'ont pas été retrouvés dans le référentiel ; ils ont été identifiés et conservés.
- Les données de chantiers et d'événements ne constituent pas nécessairement un historique exhaustif.
- Les tables de liaison peuvent multiplier les associations pour une même mesure ; les agrégations doivent éviter les doubles comptages.
- Le bilan technique du 3 décembre 2026 signalait l'absence de `cle_date` dans les trois tables de liaison exportées initialement. La présence et la cohérence de cette clé dans les tables Delta finales restent à vérifier.

## 9. État d'avancement

Les lots 1 à 6 sont terminés selon l'avancement confirmé au 9 décembre 2026 : cadrage/collecte, architecture/ingestion, traitements PySpark, modèle dimensionnel/exports Parquet, intégration Databricks/Delta et dashboards Power BI.

Restent à finaliser ou à confirmer :
- les analyses complémentaires et l'exploitation SIG (Folium et QGIS) ;
- la documentation technique complète, le rapport et la soutenance.

Voir [Feuille de route](roadmap.md).

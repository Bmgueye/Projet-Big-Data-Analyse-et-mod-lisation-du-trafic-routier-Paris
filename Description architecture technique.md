## Architecture technique et infrastructure de stockage

### 1. Vue d'ensemble

L'architecture technique de ce projet repose sur une combinaison de plusieurs technologies complémentaires : **Python, MongoDB Atlas, Google Drive, Google Colab, PySpark et Shapely**.

Elle a été conçue pour répondre à une problématique principale : traiter et exploiter des données géographiques et des données de circulation présentant des volumes et des structures différents.

L'architecture s'organise autour de cinq étapes : la collecte des données, leur stockage, leur traitement, leur transformation en modèle analytique et leur exploitation à travers des outils de visualisation.

### 2. Collecte et ingestion des données

Les données proviennent de cinq jeux de données ouverts publiés sur la plateforme **Paris Open Data** :

- Référentiel des comptages routiers.
- Comptages routiers permanents.
- Événements de circulation.
- Chantiers perturbants.
- Chantiers à Paris.

L'extraction des données est réalisée à partir des API de Paris Open Data à l'aide de Python.

Cette première étape permet de récupérer les données, de contrôler leur structure et de les orienter vers les espaces de stockage adaptés à leur nature.

### 3. Couche de stockage

Le stockage repose sur deux solutions complémentaires : MongoDB Atlas et Google Drive.

**MongoDB Atlas – Stockage des données descriptives et géographiques**

MongoDB Atlas est utilisé pour stocker les données structurées et les informations géographiques associées aux tronçons routiers, aux chantiers et aux événements.

Une base de données nommée `observatoire_mobilite_paris` a été créée. Elle comprend quatre collections :

| Collection | Nombre de documents |
|---|---:|
| `referentiel_routier` | 3 348 |
| `chantiers_a_paris` | 5 602 |
| `chantiers_perturbants` | 87 |
| `evenements_circulation` | 99 |

Le choix de MongoDB permet de gérer les données descriptives et les structures géographiques associées aux différents objets du projet.

**Google Drive – Stockage des données volumineuses**

Les mesures de circulation sont stockées séparément dans Google Drive au format **Parquet**.

Ce choix est adapté au volume important du jeu de données, qui représente environ **29,19 millions de mesures horaires de circulation**.

Le format Parquet, orienté colonnes, facilite la lecture et le traitement analytique des données avec Apache Spark.

Cette séparation permet d'éviter de charger l'ensemble des mesures volumineuses dans MongoDB et d'utiliser chaque solution pour le type de données auquel elle est la mieux adaptée.

### 4. Couche de traitement et de transformation

**Google Colab** constitue l'environnement central d'exécution des traitements.

Il permet de connecter les deux espaces de stockage et de réaliser les opérations de préparation et d'enrichissement des données.

Les principales technologies utilisées sont :

| Technologie | Rôle |
|---|---|
| Python | Extraction, ingestion et traitements complémentaires |
| PySpark | Traitement des volumes importants, nettoyage et transformations |
| Shapely | Manipulation des géométries et calculs spatiaux |
| PyArrow | Contrôle des fichiers Parquet et concaténation des données mensuelles |
| MongoDB / PyMongo | Connexion et récupération des collections MongoDB Atlas |

Les traitements réalisés comprennent notamment :

- Chargement des données depuis MongoDB Atlas et Google Drive.
- Vérification des schémas et des types de données.
- Nettoyage et contrôle de la qualité des données.
- Gestion des valeurs manquantes et des doublons.
- Normalisation des géométries géographiques.
- Réalisation de jointures spatiales entre tronçons routiers, chantiers et événements.
- Réalisation de jointures temporelles à partir des périodes d'activité.
- Enrichissement des mesures de circulation.
- Construction du modèle de données analytique.

L'utilisation de PySpark permet de traiter efficacement les 29,19 millions de mesures sans devoir les charger intégralement dans un DataFrame Pandas.

Shapely est notamment utilisé pour les opérations géométriques, tandis que les index spatiaux STRtree permettent d'accélérer la recherche des intersections entre les objets géographiques.

### 5. Couche de données transformées et modélisation

À l'issue des traitements, les données enrichies sont exportées dans Google Drive au format Parquet, dans le répertoire `02_DONNEES_TRANSFORMEES`.

Les données sont organisées selon une logique de modélisation dimensionnelle comprenant :

- **Une table de faits :** `FACT_TRAFFIC`, qui centralise les mesures horaires de circulation.
- **Cinq dimensions :** `DIM_TRONCON`, `DIM_DATE`, `DIM_CHANTIER_PARIS`, `DIM_CHANTIER_PERTURBANT` et `DIM_EVENEMENT`.
- **Trois tables de liaison :** `BRIDGE_TRAFIC_CHANTIERS`, `BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS` et `BRIDGE_TRAFIC_EVENEMENTS`.

Cette organisation permet de structurer les relations entre les mesures de circulation et les différentes perturbations urbaines.

Les tables de liaison permettent notamment de gérer les relations multiples entre une mesure de trafic et plusieurs chantiers ou événements, sans multiplier les lignes dans la table de faits.

Les fichiers Parquet exportés sont ensuite rechargés dans Spark afin de vérifier leur structure, leur volumétrie et la cohérence des données.

### 6. Couche d'exploitation et de visualisation

Les données transformées constituent la base des analyses et des restitutions du projet.

Trois outils principaux sont prévus pour leur exploitation :

**Python / Folium**

Utilisé pour construire un observatoire cartographique interactif permettant de représenter les tronçons routiers, les emprises des chantiers, les chantiers perturbants et les événements de circulation sur un fond cartographique IGN.

**Power BI**

Prévu pour la création de tableaux de bord permettant d'analyser les indicateurs de circulation, les évolutions temporelles et les relations entre le trafic et les perturbations urbaines.

**QGIS**

Utilisé pour l'exploitation géographique des données, la représentation des objets spatiaux et les analyses SIG complémentaires.

### 7. Justification des choix technologiques

Cette architecture repose sur plusieurs choix techniques :

- **Séparation du stockage :** MongoDB Atlas pour les données descriptives et géographiques, Google Drive pour les données de circulation volumineuses.
- **Traitement des volumes importants :** PySpark pour le nettoyage, les transformations et les agrégations des mesures de trafic.
- **Traitement géospatial :** Shapely et STRtree pour les calculs géométriques et les rapprochements spatiaux.
- **Format de stockage analytique :** Parquet pour optimiser la conservation et la lecture des données transformées.
- **Environnement collaboratif :** Google Colab pour centraliser l'exécution des traitements et faciliter le développement.
- **Exploitation multi-outils :** Python/Folium, Power BI et QGIS pour proposer différentes formes d'analyse et de restitution.

Cette architecture permet de combiner le traitement de données volumineuses, l'analyse géographique et l'exploitation décisionnelle au sein d'une chaîne de traitement cohérente et évolutive.

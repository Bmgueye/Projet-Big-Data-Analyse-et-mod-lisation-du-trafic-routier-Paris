# Projet Big Data — Analyse et modélisation du trafic routier à Paris

## 1. Présentation du projet

**Titre :** Analyse et modélisation du trafic routier à Paris à partir des données de circulation et des perturbations urbaines.

### Objectif

Ce projet consiste à exploiter les données ouvertes de la Ville de Paris afin d'étudier la circulation routière et d'analyser les liens spatiaux et temporels entre le trafic, les chantiers et les événements susceptibles de perturber la circulation.

Les principaux objectifs sont :
- Collecter et centraliser plusieurs sources de données ouvertes.
- Préparer et nettoyer les données de circulation.
- Exploiter les informations géographiques des tronçons routiers, des chantiers et des événements.
- Réaliser des jointures spatiales et temporelles.
- Construire un modèle de données analytique.
- Préparer les données pour leur exploitation avec Python, Power BI et QGIS.

## 2. Sources de données

Les données proviennent de cinq jeux de données issus de la plateforme Paris Open Data.

| Jeu de données | Description |
|---|---|
| `referentiel-comptages-routiers` | Référentiel des tronçons routiers et de leurs géométries |
| `comptages-routiers-permanents` | Mesures horaires de circulation : débit, densité et état du trafic |
| `circulation_evenement` | Événements de circulation : accidents, fermetures et travaux |
| `chantiers-perturbants` | Chantiers susceptibles de perturber la circulation |
| `chantiers-a-paris` | Emprises géographiques des chantiers parisiens |

### Volumétrie des données collectées

| Source | Nombre d'enregistrements |
|---|---:|
| Référentiel routier | 3 348 |
| Comptages routiers permanents | 29 190 336 mesures |
| Chantiers à Paris | 5 602 |
| Chantiers perturbants | 87 |
| Événements de circulation | 99 |

La période couverte par les mesures de circulation va du **1er octobre 2025 au 27 novembre 2026**.

Les extractions ont été réalisées à partir des API de Paris Open Data.

## 3. Architecture technique

L'architecture repose sur plusieurs technologies complémentaires afin de gérer les différents volumes et types de données.

### Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Extraction, préparation et traitements complémentaires |
| PySpark | Traitement et transformation des données volumineuses |
| MongoDB Atlas | Stockage des référentiels, chantiers et événements |
| Google Colab | Environnement d'exécution des traitements |
| Google Drive | Stockage des fichiers Parquet |
| PyArrow | Contrôle des fichiers Parquet et concaténation des fichiers mensuels |
| Shapely | Manipulation géométrique et jointures spatiales |
| STRtree | Indexation spatiale et accélération des recherches d'intersections |
| Power BI | Visualisation et analyse décisionnelle envisagées |
| QGIS | Exploitation et représentation cartographique envisagées |

### Organisation du stockage

**MongoDB Atlas**

Une base de données nommée `observatoire_mobilite_paris` a été créée avec quatre collections :

| Collection | Documents |
|---|---:|
| `referentiel_routier` | 3 348 |
| `chantiers_a_paris` | 5 602 |
| `chantiers_perturbants` | 87 |
| `evenements_circulation` | 99 |

**Google Drive**

Les données volumineuses de circulation ont été conservées au format Parquet afin de faciliter leur lecture et leur traitement avec Spark.

Le répertoire principal du projet est :

```text
Projet_BigData_Mobilite_Paris/
│
├── 01_DONNEES_BRUTES/
│   └── Comptages_routiers/
│       └── comptages_routiers_complet.parquet
│
└── 02_DONNEES_TRANSFORMEES/
    ├── FACT_TRAFFIC/
    ├── DIM_TRONCON/
    ├── DIM_DATE/
    ├── DIM_CHANTIER_PARIS/
    ├── DIM_CHANTIER_PERTURBANT/
    ├── DIM_EVENEMENT/
    ├── BRIDGE_TRAFIC_CHANTIERS/
    ├── BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS/
    └── BRIDGE_TRAFIC_EVENEMENTS/
```

Le choix de séparer MongoDB et Parquet permet d'adapter le stockage à la nature et au volume des données.

Les identifiants et mots de passe de connexion à MongoDB sont gérés séparément, notamment au moyen des secrets de Google Colab, et ne doivent pas être publiés dans le dépôt GitHub.

## 4. Préparation et nettoyage des données

Les données ont été chargées dans l'environnement Google Colab, puis préparées à l'aide de PySpark.

Les principales opérations réalisées sont :

- Chargement des fichiers Parquet depuis Google Drive.
- Connexion à MongoDB Atlas et récupération des collections.
- Vérification des schémas et des types de données.
- Contrôle des valeurs nulles et des doublons.
- Vérification des identifiants des tronçons routiers.
- Contrôle des dates et des périodes de mesure.
- Vérification de la cohérence des géométries.
- Création et vérification des clés métier.

### Contrôle qualité des mesures de circulation

La table de mesures contient 29 190 336 enregistrements.

Les principaux contrôles ont montré :

| Indicateur | Résultat |
|---|---:|
| Nombre de mesures | 29 190 336 |
| Identifiants de mesure distincts | 29 190 336 |
| Tronçons distincts | 2 988 |
| Horodatages distincts | 9 803 |
| Valeurs `q` manquantes | 45,43 % |
| Valeurs `k` manquantes | 42,85 % |
| Géométries manquantes | Environ 1,10 % |

Les valeurs manquantes de débit (`q`) et de densité (`k`) ont été conservées. Elles n'ont pas été remplacées par zéro afin de ne pas introduire de biais dans les analyses.

Les états de circulation ont également été contrôlés :

| État du trafic | Nombre de mesures |
|---|---:|
| Fluide | 14 522 408 |
| Inconnu | 12 507 781 |
| Pré-saturé | 1 404 437 |
| Saturé | 545 571 |
| Bloqué | 210 128 |
| Non renseigné | 11 |

## 5. Traitement des données géographiques

Une attention particulière a été portée à la préparation des géométries.

Les opérations réalisées comprennent :

- Extraction des géométries à partir des structures GeoJSON.
- Normalisation des géométries des routes, chantiers et événements.
- Extraction des coordonnées géographiques.
- Vérification des géométries manquantes ou invalides.
- Transformation des coordonnées vers le système de référence Lambert 93 (EPSG:2154) pour les calculs métriques.
- Indexation spatiale avec STRtree pour accélérer les recherches d'intersections.

Les coordonnées des sources géographiques sont exploitées en WGS84 avant leur transformation pour les calculs spatiaux.

## 6. Enrichissement des données par jointures spatiales et temporelles

Cette étape consiste à associer les mesures de circulation aux tronçons routiers, aux chantiers et aux événements.

### 6.1 Rattachement des mesures au référentiel routier

Une jointure a été réalisée entre les mesures de circulation et le référentiel des tronçons routiers.

Résultats :
- 2 988 tronçons distincts dans les mesures de trafic.
- 2 950 tronçons retrouvés dans le référentiel.
- 38 tronçons non retrouvés.
- 28 897 180 mesures disposant de coordonnées géographiques, soit environ 99 % des mesures.

Les mesures non géolocalisées ont été conservées dans la table de faits.

### 6.2 Association avec les chantiers à Paris

Une jointure spatiale a été réalisée entre les géométries des tronçons routiers et les emprises des chantiers.

Une seconde étape temporelle a permis de rapprocher les associations des périodes de mesure du trafic et des dates des chantiers.

Résultats :

| Indicateur | Résultat |
|---|---:|
| Correspondances spatiales initiales | 354 |
| Correspondances compatibles temporellement | 332 |
| Tronçons concernés par les correspondances temporelles | 245 |
| Chantiers concernés par les correspondances temporelles | 248 |
| Associations entre mesures et chantiers | 852 867 |
| Mesures distinctes concernées | 671 663 |

La longueur d'intersection entre les tronçons routiers et les emprises a également été calculée.

### 6.3 Association avec les chantiers perturbants

Les géométries des chantiers perturbants ont été normalisées avant leur rapprochement avec les tronçons routiers.

Les dates ont également été contrôlées afin d'exclure les associations présentant des périodes incohérentes.

Résultats :

| Indicateur | Résultat |
|---|---:|
| Correspondances spatiales | 70 |
| Correspondances compatibles temporellement | 60 |
| Chantiers concernés | 25 |
| Tronçons concernés | 58 |
| Associations entre mesures et chantiers | 225 476 |

### 6.4 Association avec les événements de circulation

Les événements ont été traités à partir de leurs polylignes géographiques.

Les coordonnées ont été normalisées afin de construire des géométries de type LineString et de les comparer aux géométries des tronçons routiers.

Une difficulté technique liée à de très légers écarts numériques a été rencontrée pour certaines intersections.

Une tolérance technique de 1 millimètre a été utilisée pour récupérer les quasi-intersections. Il s'agit d'une correction numérique et non d'un tampon opérationnel autour des routes.

Trois types de relations spatiales ont été conservés :
- Intersection ponctuelle.
- Quasi-intersection technique.
- Intersection linéaire.

Résultats :

| Indicateur | Résultat |
|---|---:|
| Associations spatiales complètes | 281 |
| Événements concernés | 98 |
| Tronçons concernés | 201 |
| Associations entre mesures et événements | 195 288 |
| Mesures distinctes concernées | 155 186 |

## 7. Construction du modèle de données

À l'issue des traitements, un modèle dimensionnel a été construit pour organiser les données et faciliter leur exploitation analytique.

Il repose sur une table de faits, cinq dimensions et trois tables de liaison.

### 7.1 Table de faits : FACT_TRAFFIC

La table `FACT_TRAFFIC` constitue la table centrale du modèle.

Elle contient 29 190 336 lignes et 17 colonnes.

Principaux champs :

| Champ | Description |
|---|---|
| `cle_mesure` | Identifiant unique de la mesure |
| `iu_ac` | Identifiant du tronçon routier |
| `libelle` | Libellé du tronçon |
| `t_1h` | Date et heure de la mesure |
| `date_mesure` | Date de la mesure |
| `q` | Débit de circulation |
| `k` | Densité de circulation |
| `etat_trafic` | État du trafic |
| `etat_barre` | État de la barre de circulation |
| `longitude`, `latitude` | Coordonnées du tronçon |
| `libelle_ref` | Libellé issu du référentiel routier |
| `nb_emprises_paris_associees` | Nombre d'emprises de chantiers associées |
| `presence_emprise_paris` | Indicateur de présence d'une emprise |
| `cle_date` | Clé de rattachement à la dimension date |
| `annee`, `mois` | Attributs temporels |

La clé `cle_mesure` a été contrôlée : les 29 190 336 identifiants sont distincts et aucune valeur nulle n'a été détectée.

### 7.2 Dimensions

| Dimension | Nombre de lignes | Description |
|---|---:|---|
| `DIM_TRONCON` | 3 348 | Référentiel des tronçons et géométries routières |
| `DIM_DATE` | 424 | Calendrier et attributs temporels |
| `DIM_CHANTIER_PARIS` | 5 602 | Informations descriptives des chantiers parisiens |
| `DIM_CHANTIER_PERTURBANT` | 87 | Informations sur les chantiers perturbants |
| `DIM_EVENEMENT` | 99 | Informations sur les événements de circulation |

La dimension date contient 423 dates calendaires, complétées par une clé technique `0` pour les dates inconnues.

### 7.3 Tables de liaison

Les tables de liaison permettent de gérer les relations multiples entre les mesures de circulation et les perturbations urbaines.

| Table | Nombre de lignes | Description |
|---|---:|---|
| `BRIDGE_TRAFIC_CHANTIERS` | 852 867 | Associations trafic / chantiers parisiens |
| `BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS` | 225 476 | Associations trafic / chantiers perturbants |
| `BRIDGE_TRAFIC_EVENEMENTS` | 195 288 | Associations trafic / événements |

Ces tables permettent de conserver plusieurs associations pour une même mesure sans dupliquer les enregistrements dans la table de faits.

## 8. Exportation et validation des tables

Les tables transformées ont été exportées au format Parquet dans Google Drive, dans le répertoire `02_DONNEES_TRANSFORMEES`.

Les opérations de validation ont porté sur :
- La présence des répertoires et des fichiers Parquet.
- La présence du fichier `_SUCCESS`.
- Le rechargement des tables avec Spark.
- La vérification des nombres de lignes.
- Le contrôle des clés et de la structure des tables.
- La vérification des volumes exportés.

### Résultats des exports

| Table | Nombre de lignes | Taille approximative |
|---|---:|---:|
| `FACT_TRAFFIC` | 29 190 336 | 461,87 Mo |
| `DIM_TRONCON` | 3 348 | 0,32 Mo |
| `DIM_DATE` | 424 | 0,01 Mo |
| `DIM_CHANTIER_PARIS` | 5 602 | 1,06 Mo |
| `DIM_CHANTIER_PERTURBANT` | 87 | 0,04 Mo |
| `DIM_EVENEMENT` | 99 | 0,02 Mo |
| `BRIDGE_TRAFIC_CHANTIERS` | 852 867 | Export validé |
| `BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS` | 225 476 | Export validé |
| `BRIDGE_TRAFIC_EVENEMENTS` | 195 288 | Export validé |

Les neuf tables ont été exportées, rechargées et contrôlées avec succès.

## 9. Limites méthodologiques et points de vigilance

Plusieurs précautions doivent être prises en compte lors de l'exploitation des résultats.

| Sujet | Limite ou précaution |
|---|---|
| Valeurs manquantes de `q` et `k` | Ne pas les remplacer par zéro. |
| Chantiers à Paris | Le jeu de données représente un état courant des emprises et ne constitue pas un historique exhaustif des chantiers terminés. |
| Chantiers perturbants | Le jeu de données n'est pas exhaustif et concerne principalement certains travaux sur les axes routiers. |
| Événements de circulation | La couverture historique dépend des données disponibles au moment de l'extraction. |
| Jointures spatiales | Une intersection ou une proximité géographique ne démontre pas à elle seule une causalité sur la congestion. |
| Tables de liaison | Une même mesure pouvant être associée à plusieurs chantiers ou événements, il faut éviter les doubles comptages dans les agrégations. |

**Point technique restant à finaliser :** les trois tables de liaison ont été exportées sans la colonne `cle_date`. L'ajout de cette clé est prévu, mais n'a pas encore été effectué.

## 10. Bilan de la préparation des données

La chaîne de traitement mise en place couvre les principales étapes d'un projet Big Data :

1. Extraction des données depuis les API Paris Open Data.
2. Injection des référentiels et événements dans MongoDB Atlas.
3. Stockage des mesures volumineuses au format Parquet.
4. Chargement des données dans PySpark.
5. Nettoyage et contrôle de qualité.
6. Normalisation des données géographiques.
7. Réalisation des jointures spatiales et temporelles.
8. Construction de la table de faits et des dimensions.
9. Création des tables de liaison.
10. Exportation et validation des tables transformées.

Cette phase a permis de constituer une base de données structurée, enrichie et exploitable pour les prochaines étapes du projet.

## 11. Prochaines étapes

Les travaux à poursuivre sont les suivants :

- Ajouter la clé `cle_date` aux trois tables de liaison et valider les nouveaux exports.
- Poursuivre l'analyse exploratoire des mesures de circulation.
- Réaliser des visualisations avec Python et Folium.
- Construire les tableaux de bord analytiques avec Power BI.
- Exploiter les données géographiques avec QGIS.
- Étudier les relations entre les niveaux de trafic et les perturbations urbaines.
- Envisager des analyses statistiques et des modèles prédictifs selon la qualité et la disponibilité des données.

---

**Projet réalisé avec Python, PySpark, MongoDB Atlas, Google Colab, Google Drive, PyArrow et Shapely.**

*Données issues de la plateforme Paris Open Data.*

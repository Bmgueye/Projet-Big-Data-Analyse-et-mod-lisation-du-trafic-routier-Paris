# Observatoire de la mobilité urbaine à Paris — Projet Big Data

**Titre :** Analyse et modélisation du trafic routier à Paris à partir des données de circulation et des perturbations urbaines.

Ce projet exploite les données ouvertes de la Ville de Paris pour analyser la circulation routière et étudier les associations spatiales et temporelles entre mesures de trafic, chantiers et événements de circulation.

> **État du projet au 9 décembre 2026 :** les lots 1 à 6 sont terminés selon l'avancement confirmé. Les analyses SIG complémentaires et la documentation/soutenance restent à finaliser ou à confirmer.

## Objectifs
- Collecter et préparer cinq jeux de données issus de Paris Open Data.
- Stocker les données descriptives dans MongoDB Atlas et les mesures volumineuses au format Parquet.
- Traiter les données avec Python, PySpark et des bibliothèques géospatiales.
- Construire un modèle dimensionnel composé d'une table de faits, de cinq dimensions et de trois tables de liaison.
- Importer les fichiers Parquet dans Databricks et créer les tables Delta.
- Connecter Power BI à Databricks et exploiter le modèle pour réaliser les tableaux de bord.
- Compléter la valorisation géographique avec Folium et QGIS.



## Documentation du projet

- [Contexte du projet et analyses prévues](docs/contexte-et-analyses.md) — contexte métier, problématique, objectifs, périmètre des données et axes d'analyse.
- [Gestion de projet avec Trello](docs/gestion-de-projet-trello.md) — organisation Kanban, huit lots, statuts, étiquettes et règles de suivi.
- [Architecture technique](docs/architecture.md) — architecture de stockage et de traitement en six étapes.
- [Modèle dimensionnel](docs/data_model.md) — table de faits, dimensions et tables de liaison.
- [Méthodologie et limites](docs/methodology.md) — contrôles qualité, jointures et précautions d'interprétation.
- [Feuille de route](docs/roadmap.md) — état d'avancement et travaux restant à finaliser.

## Architecture technique en six étapes
1. **Sources :** cinq jeux de données Paris Open Data accessibles par API.
2. **Extraction et stockage :** Python pour l'extraction ; MongoDB Atlas pour les référentiels, chantiers et événements ; Google Drive pour les données volumineuses au format Parquet.
3. **Traitement :** Google Colab, Python, PySpark, PyArrow, Shapely et STRtree pour le chargement, le nettoyage, les transformations géographiques et temporelles, les jointures et la modélisation.
4. **Données transformées :** modèle dimensionnel exporté au format Parquet sur Google Drive.
5. **Intégration et mise à disposition :** Databricks, workflow `default`, import des fichiers Parquet et création des neuf tables Delta.
6. **Exploitation :** connexion Databricks–Power BI et réalisation des dashboards ; exploitation SIG complémentaire avec Folium et QGIS.

Voir [docs/architecture.md](docs/architecture.md) pour le détail de chaque étape.

## Sources de données
| Jeu de données | Rôle | Volume indiqué dans le bilan technique |
|---|---|---:|
| `referentiel-comptages-routiers` | Référentiel des tronçons et géométries routières | 3 348 tronçons |
| `comptages-routiers-permanents` | Mesures horaires de circulation | 29 190 336 mesures |
| `circulation_evenement` | Événements pouvant perturber la circulation | 99 enregistrements |
| `chantiers-perturbants` | Chantiers perturbants | 87 enregistrements |
| `chantiers-a-paris` | Emprises géographiques des chantiers | 5 602 emprises |

La période couverte par les mesures chargées dans la table de faits va du **1er octobre 2025 au 27 novembre 2026**. Voir [docs/data_sources.md](docs/data_sources.md).

## Architecture de stockage
- **MongoDB Atlas :** base `observatoire_mobilite_paris`, avec quatre collections : `referentiel_routier`, `chantiers_a_paris`, `chantiers_perturbants` et `evenements_circulation`.
- **Google Drive :** stockage des fichiers Parquet bruts et transformés.
- **Databricks :** couche d'intégration et de mise à disposition des données analytiques sous forme de tables Delta.
- **Power BI :** connexion directe à Databricks pour exploiter le modèle et construire les tableaux de bord.

Les 29 millions de mesures horaires ont été conservées hors de MongoDB afin d'utiliser un format adapté aux traitements analytiques volumineux.

## Modèle dimensionnel
| Table | Type | Lignes indiquées dans le bilan |
|---|---|---:|
| `FACT_TRAFFIC` | Table de faits | 29 190 336 |
| `DIM_TRONCON` | Dimension | 3 348 |
| `DIM_DATE` | Dimension | 424 |
| `DIM_CHANTIER_PARIS` | Dimension | 5 602 |
| `DIM_CHANTIER_PERTURBANT` | Dimension | 87 |
| `DIM_EVENEMENT` | Dimension | 99 |
| `BRIDGE_TRAFIC_CHANTIERS` | Table de liaison | 852 867 |
| `BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS` | Table de liaison | 225 476 |
| `BRIDGE_TRAFIC_EVENEMENTS` | Table de liaison | 195 288 |

Voir [docs/data_model.md](docs/data_model.md) pour le détail du modèle.

## Résultats techniques obtenus
- Extraction des cinq sources Paris Open Data.
- Alimentation de quatre collections MongoDB Atlas.
- Chargement, nettoyage et contrôle qualité des mesures avec PySpark.
- Normalisation des géométries en Lambert 93 (EPSG:2154) pour les calculs métriques.
- Jointures spatiales et temporelles entre le trafic, les tronçons, les chantiers et les événements.
- Construction et export des neuf tables du modèle dimensionnel au format Parquet.
- Import des fichiers Parquet dans Databricks avec le workflow `default` et création des tables Delta.
- Connexion de Power BI à Databricks et réalisation des dashboards.

## Contrôles qualité et limites méthodologiques
Les contrôles rapportés sur `FACT_TRAFFIC` comprennent 29 190 336 mesures, 29 190 336 clés `cle_mesure` distinctes et aucune clé nulle. Le bilan technique relève notamment 45,43 % de valeurs `q` manquantes, 42,85 % de valeurs `k` manquantes et environ 1,10 % de mesures sans géométrie de référence.

Précautions à conserver :
- Les valeurs manquantes de `q` et `k` ne doivent pas être remplacées par zéro.
- Les 38 tronçons non retrouvés dans le référentiel ont été identifiés et conservés dans les mesures.
- Les données de chantiers et d'événements ne constituent pas nécessairement un historique exhaustif.
- Une association spatiale et temporelle ne démontre pas à elle seule une causalité entre perturbation et congestion.
- Les tables de liaison peuvent créer plusieurs associations pour une même mesure : éviter les doubles comptages dans les agrégations.
- Vérifier la présence et la cohérence de `cle_date` dans les trois tables de liaison de la version Delta finale ; le bilan technique du 3 décembre signalait son absence dans les exports Parquet initiaux.

Voir [docs/methodology.md](docs/methodology.md).

## Avancement du projet
| Lot | Intitulé | Statut |
|---|---|---|
| 01 | Cadrage et collecte des données | Terminé |
| 02 | Architecture et ingestion | Terminé |
| 03 | Traitements PySpark et jointures spatiales | Terminé |
| 04 | Modélisation dimensionnelle et export Parquet | Terminé |
| 05 | Databricks et tables Delta | Terminé |
| 06 | Connexion Power BI et dashboards | Terminé |
| 07 | Analyses complémentaires et exploitation SIG | À finaliser / à confirmer |
| 08 | Documentation et soutenance | À faire |

Voir [docs/roadmap.md](docs/roadmap.md).

## Organisation du dépôt
```text
.
├── databricks/       # Documentation Databricks et requêtes SQL de contrôle
├── data/             # Emplacements documentés ; données réelles non versionnées
├── docs/             # Architecture, sources, modèle et méthodologie
├── notebooks/        # Notebooks réels Python / PySpark à intégrer
├── powerbi/          # Documentation du modèle et des dashboards
├── sig/              # Travaux Folium et QGIS
├── src/              # Code Python organisé par responsabilité
└── tests/            # Tests et contrôles à développer
```

## Démarrage et contribution
Les traitements ont été exécutés dans Google Colab et Databricks. Les notebooks et scripts réellement utilisés doivent être ajoutés au dépôt après retrait des sorties volumineuses, données sensibles et secrets. Voir [docs/installation.md](docs/installation.md) et [CONTRIBUTING.md](CONTRIBUTING.md).

## Confidentialité
- Ne jamais committer de mot de passe, token, chaîne de connexion ou fichier `.env`.
- Ne pas versionner les données brutes, les fichiers Parquet volumineux, les bases locales ou les données géographiques sensibles.
- Les exports Power BI doivent être vérifiés avant publication.
- Ne publier que des extraits de données autorisés, anonymisés et de petite taille.

**Technologies :** Python · PySpark · MongoDB Atlas · Google Colab · Google Drive · PyArrow · Shapely · STRtree · Parquet · Databricks · Delta Lake · Power BI · Folium · QGIS.

**Sources :** Paris Open Data.

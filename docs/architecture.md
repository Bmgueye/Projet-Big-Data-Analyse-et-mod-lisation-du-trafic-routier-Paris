# Architecture technique

L'architecture du projet est organisée en six étapes, depuis la collecte des données ouvertes jusqu'à leur exploitation analytique et géographique.

## Étape 1 — Sources de données
Cinq jeux de données de Paris Open Data sont utilisés : référentiel de comptages routiers, comptages routiers permanents, événements de circulation, chantiers perturbants et chantiers à Paris.

## Étape 2 — Extraction et couche de stockage
L'extraction et la préparation initiale sont réalisées en Python à partir des API.
- **MongoDB Atlas**, base `observatoire_mobilite_paris`, conserve les référentiels, chantiers et événements.
- **Google Drive** conserve les mesures de trafic volumineuses au format Parquet.

## Étape 3 — Couche de traitement
Google Colab est utilisé avec Python et PySpark pour le chargement, le nettoyage, les contrôles qualité, la normalisation des géométries, les jointures spatiales et temporelles et la construction du modèle dimensionnel. Shapely et STRtree accélèrent les recherches spatiales ; PyArrow est utilisé pour les contrôles et manipulations Parquet.

## Étape 4 — Données transformées
Le modèle dimensionnel est exporté sur Google Drive au format Parquet. Il comprend une table de faits, cinq dimensions et trois tables de liaison.

## Étape 5 — Intégration et mise à disposition : Databricks
Les fichiers Parquet transformés sont importés dans Databricks à l'aide du workflow `default`. Les neuf tables Delta sont créées dans Databricks afin de disposer d'une couche analytique exploitable. Cette couche met les données à disposition de Power BI. Les paramètres privés du catalogue, du schéma et du point d'accès SQL ne sont pas publiés.

## Étape 6 — Couche d'exploitation
- **Power BI :** connexion à Databricks et réalisation des dashboards de circulation et de perturbations.
- **Python / Folium :** cartographie interactive complémentaire, à finaliser ou confirmer.
- **QGIS :** analyses géographiques et spatiales complémentaires, à finaliser ou confirmer.

## Flux synthétique
```text
Paris Open Data (5 jeux)
        |
        v
Python : extraction et préparation
        |
        +--------------------------+
        |                          |
        v                          v
MongoDB Atlas                 Google Drive
(données descriptives)        (données volumineuses / Parquet)
        |                          |
        +-------------+------------+
                      |
                      v
             Google Colab / PySpark
        nettoyage, jointures, enrichissement
                      |
                      v
          Modèle dimensionnel en Parquet
             (1 fait + 5 dimensions
               + 3 tables de liaison)
                      |
                      v
                 Databricks
           workflow default / tables Delta
                      |
                      v
                   Power BI
                dashboards

      Exploitation SIG complémentaire :
              Python / Folium / QGIS
```

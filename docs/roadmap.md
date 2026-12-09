# Feuille de route

État du projet au 9 décembre 2026, sur la base de l'avancement confirmé.

## Lots terminés
1. Cadrage et collecte des cinq sources Paris Open Data.
2. Architecture et ingestion dans MongoDB Atlas et Google Drive.
3. Traitements PySpark, contrôles qualité et jointures spatiales/temporelles.
4. Modélisation dimensionnelle et export des neuf tables au format Parquet.
5. Intégration dans Databricks via le workflow `default` et création des tables Delta.
6. Connexion de Power BI à Databricks et réalisation des dashboards.

## Lots restant à finaliser

### Lot 07 — Analyses complémentaires et exploitation SIG
- Définir les analyses complémentaires à celles déjà présentes dans Power BI.
- Réaliser les analyses géographiques et statistiques supplémentaires si nécessaires.
- Préparer les jeux de données cartographiques agrégés.
- Réaliser ou finaliser une carte interactive avec Folium.
- Réaliser ou finaliser les analyses et cartes thématiques QGIS.
- Valider les résultats et expliciter les limites méthodologiques.

L'état précis de Folium et QGIS reste à confirmer avant de considérer ces tâches comme non réalisées.

### Lot 08 — Documentation et soutenance
- Documenter les sources et les règles de préparation.
- Documenter l'architecture complète en six étapes.
- Décrire les traitements PySpark, les jointures et la modélisation.
- Décrire l'intégration Databricks / Delta Lake.
- Présenter la connexion Power BI et les indicateurs des dashboards.
- Préparer le rapport technique, le support de présentation et la démonstration.

## Vérifications techniques à conserver
- Vérifier les schémas et volumes des neuf tables Delta.
- Vérifier la présence et la cohérence de `cle_date` dans les trois tables de liaison.
- Contrôler les relations et agrégations Power BI pour éviter les doubles comptages.
- Documenter les limites des sources et les précautions d'interprétation.

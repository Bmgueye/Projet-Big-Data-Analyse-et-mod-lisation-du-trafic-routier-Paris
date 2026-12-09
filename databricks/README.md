# Databricks et Delta Lake

Cette couche de l'architecture est déclarée terminée.

Les fichiers Parquet issus du modèle dimensionnel ont été importés dans Databricks à l'aide du workflow `default`. Les neuf tables Delta ont été créées pour mettre le modèle analytique à disposition de Power BI.

À ajouter progressivement :
- les notebooks ou scripts Databricks réellement utilisés ;
- les requêtes SQL de création et de contrôle des tables ;
- une description non sensible du catalogue et du schéma ;
- les contrôles de volumes et de structure ;
- des captures d'écran expurgées des informations de connexion.

Ne jamais publier de token, secret, chaîne de connexion ou identifiant d'environnement privé.

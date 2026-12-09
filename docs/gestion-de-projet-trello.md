# Gestion de projet — Organisation et suivi dans Trello

## 1. Objectif du tableau

Le tableau Trello sert à piloter le projet **« Analyse et modélisation du trafic routier à Paris à partir des données de circulation et des perturbations urbaines »**.

Il permet de :
- visualiser l'état d'avancement des huit lots ;
- distinguer les travaux terminés de ceux qui restent à réaliser ;
- suivre les tâches au moyen de checklists ;
- identifier les priorités ;
- garder une trace des validations et des livrables.

Le tableau est organisé selon une logique Kanban : les cartes changent de liste en fonction de leur état réel.

## 2. Listes du tableau Kanban

Le tableau utilise cinq listes.

| Liste | Signification | Règle de gestion |
|---|---|---|
| **Backlog** | Éléments identifiés mais pas encore planifiés | Conserver les idées et tâches à qualifier |
| **À faire** | Travail validé et prêt à démarrer | Les lots 07 et 08 y sont placés |
| **En cours** | Travail actuellement réalisé | Déplacer une carte ici au démarrage effectif |
| **À tester / À valider** | Travail réalisé qui nécessite un contrôle | Déplacer ici avant validation finale si un contrôle est attendu |
| **Terminé** | Travail réalisé et validé | Ne placer une carte ici que lorsque ses critères de fin sont satisfaits |

## 3. Découpage du projet en huit lots

Le tableau comporte une carte principale par lot. Les sous-tâches sont suivies dans la checklist de chaque carte ; il n'est pas nécessaire de créer une carte Trello par sous-tâche.

### Lot 01 — Cadrage et collecte des données

**Statut : terminé**

- Définition des objectifs et du périmètre.
- Identification des cinq jeux de données Paris Open Data.
- Extraction via les API.
- Contrôle des volumes récupérés.

**Livrable :** données sources identifiées et collectées.

### Lot 02 — Architecture et ingestion des données

**Statut : terminé**

- Configuration de MongoDB Atlas.
- Création de la base `observatoire_mobilite_paris`.
- Alimentation des quatre collections.
- Stockage des données volumineuses au format Parquet sur Google Drive.
- Configuration de l'environnement Google Colab et des connexions.

**Livrable :** architecture de stockage et données intégrées.

### Lot 03 — Traitements Big Data et jointures spatiales

**Statut : terminé**

- Installation et configuration de PySpark.
- Chargement des données MongoDB et Parquet.
- Contrôles qualité et nettoyage.
- Normalisation des géométries.
- Transformation en Lambert 93 (EPSG:2154) pour les calculs métriques.
- Jointures spatiales et temporelles avec Shapely et STRtree.
- Enrichissement des mesures avec les informations de perturbation.

**Livrable :** données préparées et enrichies.

### Lot 04 — Modélisation dimensionnelle et export Parquet

**Statut : terminé**

- Construction de `FACT_TRAFFIC`.
- Construction des cinq dimensions.
- Construction des trois tables de liaison.
- Export des neuf tables au format Parquet.
- Contrôle des volumes et rechargement de validation.

**Livrable :** neuf tables analytiques au format Parquet.

### Lot 05 — Intégration Databricks et création des tables Delta

**Statut : terminé**

- Utilisation du workflow `default`.
- Import des fichiers Parquet depuis Google Drive.
- Création des neuf tables Delta.
- Mise à disposition du modèle analytique dans Databricks.

**Livrable :** neuf tables Delta disponibles dans Databricks.

### Lot 06 — Connexion Power BI et réalisation des dashboards

**Statut : terminé**

- Connexion de Power BI à Databricks.
- Exploitation des tables Delta.
- Construction du modèle analytique Power BI.
- Création des dashboards.

**Livrable :** dashboards Power BI réalisés.

### Lot 07 — Analyses complémentaires et exploitation SIG

**Statut : à finaliser / périmètre à confirmer**

Pistes de travail :
- définir les analyses complémentaires à celles déjà couvertes par Power BI ;
- réaliser les analyses géographiques et statistiques supplémentaires si nécessaires ;
- préparer les données cartographiques agrégées ;
- réaliser ou finaliser une cartographie interactive avec Folium ;
- réaliser ou finaliser des analyses et cartes thématiques avec QGIS ;
- valider et interpréter les résultats.

**Livrable attendu :** analyses complémentaires et supports cartographiques validés.

### Lot 08 — Documentation et soutenance finale

**Statut : à faire**

- Documenter les sources et les règles de préparation.
- Présenter l'architecture technique en six étapes.
- Décrire les traitements PySpark et les jointures.
- Présenter le modèle dimensionnel.
- Documenter l'intégration Databricks et Delta Lake.
- Présenter la connexion Power BI et les dashboards.
- Formaliser les résultats et les limites méthodologiques.
- Rédiger le rapport final.
- Préparer le support PowerPoint et la démonstration.

**Livrable attendu :** documentation, rapport et présentation de soutenance.

## 4. État initial des cartes

Au 9 décembre 2026, l'organisation initiale est la suivante :

| Liste Trello | Cartes |
|---|---|
| Backlog | Éléments non planifiés ou à qualifier |
| À faire | Lot 07 et Lot 08 |
| En cours | Aucune carte au moment du dernier point |
| À tester / À valider | Aucune carte au moment du dernier point |
| Terminé | Lots 01 à 06 |

Cet état doit être actualisé lorsque le travail évolue.

## 5. Étiquettes recommandées

Les étiquettes servent à identifier le domaine technique de chaque lot ou tâche.

- **Gestion de projet** : cadrage, organisation et suivi.
- **Data Engineering** : extraction, ingestion et stockage.
- **Big Data / PySpark** : traitements distribués.
- **Databricks / Delta Lake** : intégration et tables Delta.
- **Data Analytics** : analyses et indicateurs.
- **Power BI / DataViz** : modèle décisionnel et dashboards.
- **SIG / Géomatique** : Folium, QGIS et analyses spatiales.
- **Documentation** : rapport, architecture et soutenance.

Les priorités peuvent être indiquées dans le titre ou la description des cartes :
- **P0** : indispensable ou bloquant.
- **P1** : important pour atteindre l'objectif du projet.
- **P2** : complémentaire ou amélioration.

## 6. Structure recommandée d'une carte

Chaque carte de lot doit contenir :
1. **Un titre explicite** : numéro et nom du lot.
2. **Une description** : objectif, périmètre et résultat attendu.
3. **Une checklist** : sous-tâches à cocher au fur et à mesure.
4. **Une étiquette** : domaine technique concerné.
5. **Une priorité** : P0, P1 ou P2.
6. **Une échéance** : seulement lorsqu'une date est réellement décidée.
7. **Un livrable** : élément concret permettant de valider la fin du lot.

### Critères de passage d'une liste à l'autre

- **À faire → En cours :** le travail démarre réellement.
- **En cours → À tester / À valider :** les tâches sont réalisées, mais une vérification reste nécessaire.
- **À tester / À valider → Terminé :** les contrôles sont concluants et le livrable est disponible.
- **En cours → Terminé :** possible pour un travail simple dont la validation est immédiate.

## 7. Règles de pilotage

- Garder une carte principale par lot et utiliser les checklists pour les sous-tâches.
- Ne pas marquer un lot terminé uniquement parce que toutes ses tâches sont cochées : vérifier également le livrable.
- Conserver les lots 01 à 06 dans Terminé, conformément à l'avancement confirmé.
- Ne déplacer le lot 07 ou 08 vers En cours qu'au démarrage effectif.
- Mettre à jour les descriptions lorsqu'une décision technique change.
- Ne pas ajouter de date d'échéance fictive.
- Conserver les limites méthodologiques et les points de contrôle techniques dans les cartes concernées.

## 8. Points de vigilance du projet à suivre

- Vérifier la présence et la cohérence de `cle_date` dans les trois tables de liaison de la version Delta finale ; le bilan technique initial signalait son absence dans les exports Parquet.
- Éviter les doubles comptages lors de l'exploitation des tables de liaison.
- Ne pas interpréter une association spatiale/temporelle comme une preuve de causalité.
- Vérifier que les analyses SIG prévues ne doublonnent pas inutilement les dashboards Power BI existants.

## 9. Relation entre Trello et la documentation GitHub

Trello pilote l'avancement opérationnel : tâches, checklists, priorités et validations.

GitHub conserve les éléments techniques et documentaires : README, architecture, sources, modèle dimensionnel, notebooks, scripts, requêtes SQL et documentation des résultats.

Lorsqu'un lot est terminé, son livrable ou sa documentation associée doit être référencé dans GitHub lorsque cela est pertinent.

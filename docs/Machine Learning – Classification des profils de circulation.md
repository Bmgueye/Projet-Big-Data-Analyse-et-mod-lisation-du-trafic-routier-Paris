# Machine Learning – Classification des profils de circulation routière à Paris avec K-Means

## 1. Présentation et objectifs

Dans le cadre du projet **« Analyse et modélisation du trafic routier à Paris à partir des données de circulation et des perturbations urbaines »**, une approche de Machine Learning non supervisé a été mise en œuvre afin d'identifier différents profils de circulation sur le réseau routier parisien.

L'objectif est d'exploiter les données historiques de circulation pour regrouper automatiquement les tronçons routiers présentant des caractéristiques similaires en matière de débit et de concentration du trafic.

Pour répondre à cet objectif, l'algorithme **K-Means**, issu de la bibliothèque PySpark MLlib, a été utilisé dans l'environnement Databricks.

Cette approche permet de passer d'une analyse descriptive des données à une classification automatique des comportements de circulation.

### Objectifs métier

- Identifier les tronçons présentant des comportements de circulation similaires.
- Distinguer les axes à faible concentration, les axes à fort débit et les axes présentant une concentration élevée.
- Mettre en évidence les différences de fonctionnement du réseau routier parisien.
- Produire une typologie exploitable dans les outils de Business Intelligence et les solutions SIG.
- Préparer une base d'analyse pour de futures études sur les phénomènes de congestion.

---

## 2. Données utilisées

Le modèle repose sur les données de circulation collectées à partir des jeux de données Paris Open Data et intégrées dans l'architecture Big Data du projet.

La table principale utilisée pour le Machine Learning est :

`workspace.default.fact_traffic`

Elle contient notamment les variables suivantes :

| Variable | Description |
|---|---|
| `iu_ac` | Identifiant du tronçon routier |
| `q` | Débit de circulation |
| `k` | Concentration du trafic |
| `t_1h` | Date et heure de la mesure |
| `etat_trafic` | État de circulation |
| `longitude` | Longitude du tronçon |
| `latitude` | Latitude du tronçon |

### Volume des données

- Nombre total de mesures : **29 190 336**
- Nombre de tronçons initialement identifiés dans la table : **2 988**
- Nombre de mesures disposant simultanément d'un débit et d'une concentration renseignés : **13 047 438**
- Nombre de tronçons disposant de mesures exploitables simultanément : **1 912**

Les données couvrent les années 2025 et 2026.

---

## 3. Préparation des données – Data Preparation

Avant l'application de l'algorithme K-Means, plusieurs opérations de préparation ont été réalisées avec PySpark.

### 3.1 Nettoyage des données

Une première sélection a été effectuée afin de conserver uniquement les observations présentant :

- Un identifiant de tronçon renseigné.
- Une valeur de débit (`q`) non nulle.
- Une valeur de concentration (`k`) non nulle.

Les valeurs manquantes n'ont pas été remplacées arbitrairement par zéro afin d'éviter de fausser les résultats du clustering.

### 3.2 Agrégation par tronçon routier

Les millions de mesures horaires ont ensuite été agrégés par identifiant de tronçon (`iu_ac`).

Cette opération permet de transformer les observations temporelles en profils statistiques représentatifs de chaque tronçon sur la période étudiée.

Un seuil minimal de **1 000 mesures exploitables par tronçon** a été appliqué afin de limiter l'influence des historiques insuffisamment documentés.

Résultat :

- Tronçons avant filtrage : 1 912.
- Tronçons après filtrage : 1 761.
- Tronçons écartés : 151.

### 3.3 Feature Engineering

Six variables statistiques ont été construites pour caractériser le comportement de circulation de chaque tronçon.

| Variable | Description |
|---|---|
| `q_mediane` | Débit médian observé |
| `q_p90` | 90e percentile du débit |
| `q_stddev` | Écart-type du débit |
| `k_mediane` | Concentration médiane observée |
| `k_p90` | 90e percentile de la concentration |
| `k_stddev` | Écart-type de la concentration |

Ces indicateurs permettent de caractériser trois dimensions principales :

- Le niveau habituel de circulation.
- Les périodes de forte activité.
- La variabilité du comportement de circulation.

Les coordonnées géographiques ont été conservées pour les traitements cartographiques, mais n'ont pas été utilisées comme variables d'apprentissage.

---

## 4. Standardisation des variables

Les variables utilisées présentent des ordres de grandeur différents.

Par exemple, les valeurs de débit peuvent atteindre plusieurs milliers, tandis que les valeurs de concentration sont généralement beaucoup plus faibles.

Sans standardisation, les variables présentant les valeurs numériques les plus importantes pourraient dominer le calcul des distances utilisé par K-Means.

Pour éviter ce biais d'échelle, une standardisation a été réalisée avec `StandardScaler` de PySpark MLlib.

La standardisation repose sur la formule :

\[
Z = \frac{X-\mu}{\sigma}
\]

Avec :

- \(X\) : valeur initiale.
- \(\mu\) : moyenne de la variable.
- \(\sigma\) : écart-type de la variable.
- \(Z\) : valeur standardisée.

Les six variables ont ensuite été regroupées dans un vecteur de caractéristiques nommé `features`, utilisé comme entrée de l'algorithme.

---

## 5. Modélisation – Algorithme K-Means

### 5.1 Présentation de K-Means

K-Means est un algorithme de Machine Learning non supervisé utilisé pour effectuer du clustering (regroupement).

Contrairement à un modèle supervisé, il ne nécessite pas de données préalablement étiquetées.

Son principe consiste à répartir les observations en K groupes, appelés clusters, de manière à rapprocher les observations présentant des caractéristiques similaires.

L'algorithme fonctionne selon les grandes étapes suivantes :

1. Définition du nombre de clusters K.
2. Initialisation des centres des clusters (centroïdes).
3. Affectation de chaque observation au centroïde le plus proche.
4. Recalcul des centroïdes à partir des observations affectées.
5. Répétition du processus jusqu'à convergence ou atteinte du nombre maximal d'itérations.

Dans ce projet, chaque observation représente un tronçon routier décrit par six variables statistiques standardisées.

### 5.2 Environnement technique

L'entraînement a été réalisé avec :

- **Databricks** : environnement de traitement et d'analyse.
- **PySpark** : traitement distribué des données.
- **PySpark MLlib** : bibliothèque de Machine Learning.
- **K-Means** : algorithme de clustering non supervisé.

### 5.3 Recherche du nombre optimal de clusters

Afin de déterminer le nombre de groupes le plus pertinent, plusieurs configurations ont été testées.

Les valeurs de K comprises entre 2 et 8 ont été comparées.

Le critère d'évaluation utilisé est le coefficient de silhouette (*Silhouette Score*).

Cet indicateur permet d'évaluer la cohésion des observations au sein de leur cluster et leur séparation par rapport aux autres clusters.

Un score proche de 1 indique généralement une bonne séparation des groupes.

### Résultats de l'évaluation

| Nombre de clusters (K) | Silhouette Score |
|---:|---:|
| 2 | **0,8618** |
| 3 | 0,7841 |
| 4 | 0,6498 |
| 5 | 0,6556 |
| 6 | 0,6148 |
| 7 | 0,6068 |
| 8 | 0,4100 |

Le modèle avec K=2 obtient le meilleur score de silhouette (0,8618).

Cependant, le modèle avec K=3 présente également une bonne séparation des groupes, avec un score de 0,7841.

Le choix final s'est porté sur **K=3**, car il permet de distinguer trois profils de circulation présentant un intérêt métier et géographique plus important.

Ce choix privilégie la richesse de l'interprétation des comportements de circulation, tout en conservant une qualité de clustering satisfaisante.

---

## 6. Résultats du modèle K-Means

Après entraînement du modèle avec trois clusters, les 1 761 tronçons routiers ont été répartis automatiquement en trois groupes.

### 6.1 Répartition des clusters

| Cluster | Nombre de tronçons | Pourcentage |
|---|---:|---:|
| Cluster 0 | 1 361 | 77,29 % |
| Cluster 1 | 123 | 6,98 % |
| Cluster 2 | 277 | 15,73 % |
| **Total** | **1 761** | **100 %** |

### 6.2 Interprétation des profils

#### Cluster 0 – Faible concentration

- Nombre de tronçons : 1 361.
- Débit médian moyen : 344,32.
- Concentration médiane moyenne : 3,68.
- Débit P90 moyen : 518,91.
- Concentration P90 moyenne : 8,41.

Ce groupe représente la majorité du réseau routier étudié.

Il se caractérise par des niveaux relativement faibles de débit et de concentration, ainsi qu'une variabilité modérée.

Il correspond à des tronçons présentant globalement une activité de circulation moins importante.

#### Cluster 1 – Fort débit

- Nombre de tronçons : 123.
- Débit médian moyen : 4 098,57.
- Concentration médiane moyenne : 13,93.
- Débit P90 moyen : 5 129.
- Concentration P90 moyenne : 26,30.

Ce groupe rassemble les tronçons présentant les volumes de circulation les plus importants.

Ces axes peuvent notamment correspondre à des voies structurantes du réseau routier parisien.

Leur débit élevé ne signifie pas nécessairement qu'ils sont congestionnés : ils peuvent également absorber des volumes importants de véhicules grâce à leur capacité de circulation.

#### Cluster 2 – Concentration élevée

- Nombre de tronçons : 277.
- Débit médian moyen : 606,68.
- Concentration médiane moyenne : 13,62.
- Débit P90 moyen : 823,47.
- Concentration P90 moyenne : 39,03.

Ce groupe présente un comportement particulièrement intéressant.

Malgré un débit médian inférieur à celui du cluster 1, sa concentration médiane reste relativement élevée.

Son 90e percentile de concentration atteint 39,03, ce qui traduit des niveaux de concentration particulièrement élevés sur certaines périodes.

Ce profil mérite une attention particulière dans les analyses complémentaires consacrées aux phénomènes de congestion routière.

Il ne signifie toutefois pas que tous les tronçons de ce groupe sont systématiquement congestionnés.

---

## 7. Visualisation et intégration SIG

Afin de valoriser les résultats du Machine Learning, les prédictions ont été associées au référentiel géographique des tronçons routiers.

La jointure a été réalisée à partir de l'identifiant `iu_ac` entre :

- `ml_clusters_trafic_kmeans_k3` : résultats du clustering.
- `dim_troncon` : référentiel géographique contenant les géométries routières au format GeoJSON.

Une cartographie interactive a ensuite été réalisée avec **Folium**, en utilisant le fond cartographique officiel Plan IGN de la Géoplateforme.

### Représentation cartographique

Les trois clusters sont représentés par des couleurs distinctes :

- Vert : faible concentration.
- Bleu : fort débit.
- Orange : concentration élevée.

Chaque tronçon est représenté par sa géométrie linéaire réelle (`LineString`) et non par un simple point géographique.

La carte permet notamment :

- De visualiser la répartition spatiale des profils de circulation.
- D'activer ou de désactiver les différentes couches.
- De consulter les caractéristiques statistiques de chaque tronçon.
- D'identifier les secteurs présentant une concentration élevée.

### Résultat de la jointure géographique

| Indicateur | Résultat |
|---|---:|
| Tronçons classifiés par K-Means | 1 761 |
| Tronçons avec géométrie disponible | 1 743 |
| Tronçons sans correspondance géographique | 18 |
| Taux de correspondance | 98,98 % |

Les 18 tronçons sans correspondance géographique n'ont pas été représentés sur la carte, mais restent présents dans les résultats du modèle.

---

## 8. Stockage des résultats dans Databricks

Les prédictions finales ont été enregistrées dans une table Delta afin de faciliter leur exploitation dans les autres briques du projet.

**Table créée :**

`workspace.default.ml_clusters_trafic_kmeans_k3`

Elle contient notamment :

- L'identifiant du tronçon.
- Le nom du tronçon.
- Les indicateurs statistiques de circulation.
- Les coordonnées géographiques.
- Le numéro du cluster attribué.
- Le profil de circulation associé.
- L'algorithme utilisé.
- Le nombre de clusters retenu.
- Le coefficient de silhouette.

Cette table constitue une nouvelle source de données exploitable dans Power BI et dans les outils SIG.

---

## 9. Limites et perspectives d'amélioration

Le modèle K-Means constitue une première approche de classification des comportements de circulation. Plusieurs pistes d'amélioration peuvent être envisagées.

### Limites actuelles

- Les valeurs manquantes ont conduit à écarter une partie des mesures.
- Le seuil minimal de 1 000 mesures favorise les tronçons disposant d'un historique suffisamment complet, mais exclut certains tronçons.
- Les variables statistiques représentent des comportements agrégés sur la période étudiée et ne décrivent pas directement les variations heure par heure.
- Le coefficient de silhouette est meilleur pour K=2 que pour K=3.
- Les clusters identifient des profils statistiques et ne constituent pas une mesure directe de congestion.

### Perspectives

- Réaliser une analyse temporelle des clusters afin de distinguer les comportements aux heures de pointe et aux heures creuses.
- Croiser les résultats avec les données relatives aux événements de circulation et aux chantiers perturbateurs.
- Étudier la concentration spatiale des tronçons appartenant au cluster 2.
- Tester d'autres algorithmes de clustering et comparer leurs résultats.
- Développer une approche prédictive supervisée pour anticiper les phénomènes de congestion.
- Intégrer les résultats dans des tableaux de bord Power BI pour faciliter l'analyse décisionnelle.

---

## 10. Conclusion

L'intégration de K-Means dans ce projet a permis de mettre en œuvre une véritable démarche de Machine Learning non supervisé sur les données de circulation parisiennes.

À partir de plus de 13 millions de mesures exploitables simultanément sur le débit et la concentration, les données ont été préparées, agrégées, standardisées puis utilisées pour entraîner et comparer plusieurs configurations du modèle.

Le modèle retenu, avec trois clusters et un coefficient de silhouette de 0,7841, a permis d'identifier trois profils distincts de circulation :

- Les tronçons à faible concentration.
- Les axes présentant un fort débit.
- Les tronçons présentant une concentration élevée.

L'association de ces résultats avec les géométries du référentiel routier a permis de produire une cartographie thématique linéaire avec Folium et le fond IGN.

Cette réalisation illustre l'intérêt de combiner **Big Data, Machine Learning, analyse spatiale et SIG** pour mieux comprendre les comportements du réseau routier urbain parisien.

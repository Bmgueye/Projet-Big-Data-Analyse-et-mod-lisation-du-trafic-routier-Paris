# Pertinence et valeur ajoutée du Machine Learning (K-Means)

## 1. Pourquoi intégrer du Machine Learning dans ce projet ?

L'intégration du Machine Learning répond à un objectif précis : **identifier automatiquement les différents comportements de circulation sur le réseau routier parisien à partir de millions de mesures historiques.**

L'analyse descriptive permet de connaître les volumes de circulation et les niveaux de concentration du trafic. Cependant, elle ne permet pas, à elle seule, de distinguer facilement les tronçons qui présentent des comportements similaires ou différents sur l'ensemble de la période étudiée.

L'utilisation de l'algorithme K-Means permet de dépasser cette simple analyse descriptive en regroupant automatiquement les tronçons routiers selon leurs caractéristiques statistiques.

L'objectif n'est donc pas uniquement de mesurer le trafic, mais de construire une typologie des comportements de circulation à l'échelle du réseau routier parisien.

## 2. Quelle est la pertinence métier de cette approche ?

La principale valeur ajoutée de cette démarche est de mettre en évidence des profils de circulation qui ne seraient pas nécessairement identifiables à partir d'une analyse reposant uniquement sur le débit moyen ou médian.

En effet, deux tronçons peuvent présenter des niveaux de débit relativement proches tout en ayant des comportements de concentration différents. À l'inverse, deux axes présentant des concentrations similaires peuvent supporter des volumes de circulation très différents.

En prenant simultanément en compte six indicateurs statistiques liés au débit et à la concentration, K-Means permet d'identifier ces différences de comportement.

Le modèle a ainsi permis de distinguer trois profils :

| Profil identifié | Nombre de tronçons | Part du réseau étudié | Interprétation métier |
|---|---:|---:|---|
| Faible concentration | 1 361 | 77,29 % | Tronçons présentant globalement des niveaux de débit et de concentration plus faibles. |
| Fort débit | 123 | 6,98 % | Axes supportant les volumes de circulation les plus importants. |
| Concentration élevée | 277 | 15,73 % | Tronçons présentant une concentration importante, avec des pics de concentration particulièrement élevés. |

## 3. Un apport analytique concret : distinguer le fort débit de la forte concentration

L'un des résultats les plus intéressants du modèle concerne la distinction entre les clusters 1 et 2.

Ces deux groupes présentent des comportements différents :

| Indicateur | Cluster 1 – Fort débit | Cluster 2 – Concentration élevée |
|---|---:|---:|
| Débit médian moyen | 4 098,57 | 606,68 |
| Concentration médiane moyenne | 13,93 | 13,62 |
| Débit P90 moyen | 5 129 | 823,47 |
| Concentration P90 moyenne | 26,30 | 39,03 |

Cette comparaison met en évidence deux situations distinctes :

- Le cluster 1 regroupe des axes caractérisés par des volumes de circulation très importants.
- Le cluster 2 regroupe des axes présentant des niveaux de concentration élevés et des pics de concentration plus importants, malgré des débits nettement inférieurs.

Cette distinction est particulièrement pertinente pour l'analyse de la mobilité urbaine : **un axe à fort débit n'est pas nécessairement un axe congestionné, et un axe présentant une forte concentration mérite une analyse complémentaire même si son débit est plus modéré.**

Le modèle permet donc de ne pas assimiler systématiquement volume de circulation et congestion.

## 4. Quelle exploitation pour les acteurs de la mobilité urbaine ?

Les résultats du clustering peuvent constituer un outil d'aide à l'analyse et à la décision pour les collectivités et les services chargés de la gestion de la mobilité.

Plusieurs applications peuvent être envisagées :

**Identification des axes structurants**

Le cluster 1 permet de repérer les tronçons supportant les volumes de circulation les plus importants. Ces axes peuvent faire l'objet d'analyses spécifiques concernant leur capacité et leur fonctionnement.

**Repérage des secteurs à forte concentration**

Le cluster 2 permet de sélectionner les tronçons présentant des niveaux de concentration élevés pour approfondir l'étude des phénomènes de congestion.

**Priorisation des analyses territoriales**

La classification permet de cibler certains secteurs géographiques pour réaliser des études complémentaires, notamment en croisant les résultats avec les données relatives aux chantiers, aux événements de circulation et aux perturbations urbaines.

**Suivi de l'évolution des comportements**

En réentraînant périodiquement le modèle sur de nouvelles données, il serait possible d'étudier l'évolution des profils de circulation et d'identifier les tronçons dont le comportement statistique change.

## 5. La valeur ajoutée de l'association Big Data, Machine Learning et SIG

L'intérêt de cette approche réside également dans la complémentarité des technologies mobilisées.

- **Big Data / PySpark :** traiter et agréger plus de 29 millions de mesures de circulation.
- **Machine Learning / K-Means :** identifier automatiquement trois profils de circulation à partir de six variables statistiques.
- **Databricks / Delta Lake :** stocker les résultats de la classification dans une table structurée et réutilisable.
- **SIG / Folium / IGN :** restituer les résultats sous forme de tronçons routiers colorés selon leur profil de circulation.
- **Power BI :** exploiter les résultats pour produire des indicateurs et des tableaux de bord décisionnels.

La cartographie linéaire permet notamment de passer d'une classification purement statistique à une lecture territoriale des résultats.

Les acteurs de la mobilité peuvent ainsi visualiser directement la répartition des différents profils sur le réseau routier parisien.

## 6. Limites et précautions d'interprétation

Les clusters identifiés représentent des profils statistiques construits à partir des données historiques. Ils ne constituent pas une classification officielle des niveaux de congestion.

En particulier, le cluster « Concentration élevée » ne signifie pas que tous les tronçons concernés sont systématiquement congestionnés.

Pour confirmer les situations de congestion, il serait nécessaire de compléter cette approche par d'autres indicateurs, notamment la vitesse de circulation, la capacité des voies et les variations temporelles du trafic.

Par ailleurs, le modèle à trois clusters a été retenu pour sa pertinence métier et sa capacité à distinguer trois comportements. Le modèle à deux clusters présentait néanmoins un coefficient de silhouette supérieur (0,8618 contre 0,7841).

## 7. Conclusion : quelle est la véritable pertinence du Machine Learning dans ce projet ?

L'utilisation de K-Means a permis de transformer un volume important de données de circulation en une classification synthétique et exploitable des comportements routiers.

Au lieu de se limiter à la consultation individuelle de milliers de tronçons, il devient possible d'identifier trois grandes familles de circulation, de comparer leurs caractéristiques statistiques et de localiser leur répartition géographique.

**La véritable valeur ajoutée du Machine Learning est donc de faire émerger des profils de circulation à partir des données, afin de faciliter la compréhension du fonctionnement du réseau routier et d'orienter les analyses territoriales.**

Cette approche constitue une première étape vers la mise en place d'un observatoire intelligent de la mobilité urbaine, associant traitement massif des données, apprentissage automatique et analyse spatiale.

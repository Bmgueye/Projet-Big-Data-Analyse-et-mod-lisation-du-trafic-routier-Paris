# Sources de données

Les cinq jeux de données proviennent de Paris Open Data et sont exploités à partir de leurs API.

| Jeu de données | Fonction | Volume rapporté |
|---|---|---:|
| `referentiel-comptages-routiers` | Référentiel des tronçons et de leurs géométries | 3 348 tronçons |
| `comptages-routiers-permanents` | Mesures horaires (débit, densité, état de circulation) | 29 190 336 mesures |
| `circulation_evenement` | Événements pouvant perturber la circulation | 99 enregistrements |
| `chantiers-perturbants` | Chantiers susceptibles de perturber certains axes | 87 enregistrements |
| `chantiers-a-paris` | Emprises géographiques des chantiers parisiens | 5 602 emprises |

La période des mesures horaires chargées dans `FACT_TRAFFIC` va du 1er octobre 2025 au 27 novembre 2026.

## Stockage
- Les référentiels, chantiers et événements sont stockés dans MongoDB Atlas, base `observatoire_mobilite_paris`.
- Les mesures horaires volumineuses sont stockées au format Parquet sur Google Drive.

Les volumes sont ceux du bilan technique de préparation et d'injection daté du 3 décembre 2026. Ils doivent être recontrôlés sur les tables Delta si les données ont été réactualisées.

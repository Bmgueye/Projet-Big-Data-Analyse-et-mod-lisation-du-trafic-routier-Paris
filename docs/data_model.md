# Modèle dimensionnel

Le modèle analytique comprend une table de faits centrale, cinq dimensions descriptives et trois tables de liaison.

| Table | Type | Nombre de lignes rapporté |
|---|---|---:|
| `FACT_TRAFFIC` | Faits | 29 190 336 |
| `DIM_TRONCON` | Dimension | 3 348 |
| `DIM_DATE` | Dimension | 424 |
| `DIM_CHANTIER_PARIS` | Dimension | 5 602 |
| `DIM_CHANTIER_PERTURBANT` | Dimension | 87 |
| `DIM_EVENEMENT` | Dimension | 99 |
| `BRIDGE_TRAFIC_CHANTIERS` | Liaison | 852 867 |
| `BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS` | Liaison | 225 476 |
| `BRIDGE_TRAFIC_EVENEMENTS` | Liaison | 195 288 |

## Table de faits : FACT_TRAFFIC
Le bilan de préparation décrit 17 colonnes. Les principaux champs comprennent `cle_mesure`, `iu_ac`, `t_1h`, `date_mesure`, `q`, `k`, `etat_trafic`, `longitude`, `latitude`, `cle_date`, `annee` et `mois`.

## Dimensions
- `DIM_TRONCON` : référentiel des tronçons et géométries routières.
- `DIM_DATE` : calendrier et attributs temporels. Le bilan indique 423 dates calendaires et une clé technique 0 pour les dates inconnues.
- `DIM_CHANTIER_PARIS` : informations descriptives sur les emprises de chantiers à Paris.
- `DIM_CHANTIER_PERTURBANT` : informations sur les chantiers perturbants.
- `DIM_EVENEMENT` : informations sur les événements de circulation.

## Tables de liaison
Les tables de liaison représentent les relations multiples entre les mesures et les perturbations. Une même mesure peut être associée à plusieurs chantiers ou événements.

**Vigilance :** éviter de compter plusieurs fois une même mesure lors des agrégations. Vérifier également dans la version Delta finale la présence et la cohérence de `cle_date` dans les trois tables de liaison : le bilan du 3 décembre 2026 indiquait que cette colonne était absente des exports initiaux.

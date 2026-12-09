-- Modèle de contrôles SQL à adapter au catalogue et au schéma réels.
-- Remplacer <catalog> et <schema> après vérification de l'environnement Databricks.

SHOW TABLES IN <catalog>.<schema>;

-- Volume et unicité de la clé de la table de faits.
SELECT
  COUNT(*) AS nb_lignes,
  COUNT(DISTINCT cle_mesure) AS nb_cles_distinctes,
  SUM(CASE WHEN cle_mesure IS NULL THEN 1 ELSE 0 END) AS nb_cles_nulles
FROM <catalog>.<schema>.FACT_TRAFFIC;

-- Volumes des tables de liaison.
SELECT COUNT(*) AS nb_associations
FROM <catalog>.<schema>.BRIDGE_TRAFIC_CHANTIERS;

SELECT COUNT(*) AS nb_associations
FROM <catalog>.<schema>.BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS;

SELECT COUNT(*) AS nb_associations
FROM <catalog>.<schema>.BRIDGE_TRAFIC_EVENEMENTS;

-- Vérifier la présence de cle_date dans les trois tables de liaison.
DESCRIBE TABLE <catalog>.<schema>.BRIDGE_TRAFIC_CHANTIERS;
DESCRIBE TABLE <catalog>.<schema>.BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS;
DESCRIBE TABLE <catalog>.<schema>.BRIDGE_TRAFIC_EVENEMENTS;

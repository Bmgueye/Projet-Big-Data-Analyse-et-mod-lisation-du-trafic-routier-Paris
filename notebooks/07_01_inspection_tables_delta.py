# Databricks notebook source
# MAGIC %md
# MAGIC # 07.01 — Inspection du modèle Delta avant cartographie
# MAGIC
# MAGIC Objectif : identifier le catalogue, le schéma, les neuf tables Delta, les champs de mesure et les champs géométriques.
# MAGIC
# MAGIC Ce notebook ne calcule pas le volume complet de FACT_TRAFFIC et ne modifie aucune table.
# MAGIC Exécuter d'abord les cellules de découverte, puis vérifier les schémas affichés avant de construire les cartes Folium.

# COMMAND ----------

from pyspark.sql import functions as F

# Noms logiques attendus dans le modèle dimensionnel
EXPECTED_TABLES = {
    "FACT_TRAFFIC",
    "DIM_TRONCON",
    "DIM_DATE",
    "DIM_CHANTIER_PARIS",
    "DIM_CHANTIER_PERTURBANT",
    "DIM_EVENEMENT",
    "BRIDGE_TRAFIC_CHANTIERS",
    "BRIDGE_TRAFIC_CHANTIERS_PERTURBANTS",
    "BRIDGE_TRAFIC_EVENEMENTS",
}

SPATIAL_TABLES = {
    "DIM_TRONCON",
    "DIM_CHANTIER_PARIS",
    "DIM_CHANTIER_PERTURBANT",
    "DIM_EVENEMENT",
}

def quote_identifier(value: str) -> str:
    """Quote a Spark SQL identifier safely."""
    return "`" + value.replace("`", "``") + "`"

print("Catalogue courant / schéma courant")
spark.sql("""
    SELECT current_catalog() AS current_catalog,
           current_schema() AS current_schema
""").show(truncate=False)

# COMMAND ----------

# Découvrir les tables attendues dans les catalogues et schémas accessibles.
# Les erreurs d'accès à certains catalogues/schémas sont ignorées et affichées.
matches = []

try:
    catalogs = [row[0] for row in spark.sql("SHOW CATALOGS").collect()]
except Exception:
    catalogs = []

if not catalogs:
    # Compatibilité avec un espace utilisant le metastore historique.
    try:
        schemas = [row[0] for row in spark.sql("SHOW DATABASES").collect()]
    except Exception as exc:
        raise RuntimeError(f"Impossible de lister les schémas : {exc}")

    for schema_name in schemas:
        try:
            rows = spark.sql(
                f"SHOW TABLES IN {quote_identifier(schema_name)}"
            ).collect()
            for row in rows:
                table_name = row["tableName"]
                if table_name.upper() in EXPECTED_TABLES:
                    matches.append((None, schema_name, table_name))
        except Exception as exc:
            print(f"Schéma ignoré ({schema_name}) : {exc}")
else:
    for catalog_name in catalogs:
        try:
            schemas = [
                row[0]
                for row in spark.sql(
                    f"SHOW SCHEMAS IN {quote_identifier(catalog_name)}"
                ).collect()
            ]
        except Exception as exc:
            print(f"Catalogue ignoré ({catalog_name}) : {exc}")
            continue

        for schema_name in schemas:
            try:
                rows = spark.sql(
                    f"SHOW TABLES IN {quote_identifier(catalog_name)}.{quote_identifier(schema_name)}"
                ).collect()
                for row in rows:
                    table_name = row["tableName"]
                    if table_name.upper() in EXPECTED_TABLES:
                        matches.append((catalog_name, schema_name, table_name))
            except Exception:
                # Certains schémas peuvent être visibles mais non lisibles.
                continue

print(f"Tables du modèle retrouvées : {len(matches)} / {len(EXPECTED_TABLES)}")
for catalog_name, schema_name, table_name in sorted(
    matches, key=lambda x: x[2].upper()
):
    prefix = f"{catalog_name}." if catalog_name else ""
    print(f"- {prefix}{schema_name}.{table_name}")

# COMMAND ----------

# Afficher les schémas sans lire les 29 millions de mesures.
for catalog_name, schema_name, table_name in sorted(
    matches, key=lambda x: x[2].upper()
):
    if catalog_name:
        full_name = (
            f"{quote_identifier(catalog_name)}."
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )
    else:
        full_name = (
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )

    print("\n" + "=" * 90)
    print(full_name)
    print("=" * 90)
    spark.sql(f"DESCRIBE TABLE {full_name}").show(200, truncate=False)

# COMMAND ----------

# Inspecter les candidats géométriques sans rapatrier les tables complètes.
GEOMETRY_HINTS = (
    "geom", "geo", "shape", "geometry", "wkt",
    "coordinates", "longitude", "latitude", "lon", "lat"
)

for catalog_name, schema_name, table_name in sorted(
    matches, key=lambda x: x[2].upper()
):
    if table_name.upper() not in SPATIAL_TABLES:
        continue

    if catalog_name:
        full_name = (
            f"{quote_identifier(catalog_name)}."
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )
    else:
        full_name = (
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )

    df = spark.table(full_name)
    candidates = [
        field.name for field in df.schema.fields
        if any(hint in field.name.lower() for hint in GEOMETRY_HINTS)
    ]

    print(f"\n{table_name} — champs spatiaux candidats : {candidates}")
    if candidates:
        selected = candidates[:6]
        for column_name in selected:
            value = (
                df.select(F.col(quote_identifier(column_name)).cast("string").alias("value"))
                  .where(F.col(quote_identifier(column_name)).isNotNull())
                  .limit(1)
                  .collect()
            )
            if value:
                sample = str(value[0]["value"])
                print(f"  {column_name}: {sample[:350]}")
            else:
                print(f"  {column_name}: aucune valeur non nulle dans l'échantillon")

# COMMAND ----------

# Contrôle ciblé des champs utiles à la première carte.
# Cette étape affiche uniquement les schémas et n'effectue pas d'agrégation lourde.
for catalog_name, schema_name, table_name in matches:
    if table_name.upper() not in {"FACT_TRAFFIC", "DIM_TRONCON", "DIM_DATE"}:
        continue

    if catalog_name:
        full_name = (
            f"{quote_identifier(catalog_name)}."
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )
    else:
        full_name = (
            f"{quote_identifier(schema_name)}."
            f"{quote_identifier(table_name)}"
        )

    columns = spark.table(full_name).columns
    print(f"\n{table_name} — colonnes disponibles :")
    print(", ".join(columns))

print("\nInspection terminée. Aucun enregistrement n'a été modifié.")

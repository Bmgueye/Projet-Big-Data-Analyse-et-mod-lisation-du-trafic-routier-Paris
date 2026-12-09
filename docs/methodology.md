# Méthodologie et limites

## Contrôles qualité rapportés
Sur les 29 190 336 mesures de `FACT_TRAFFIC`, les contrôles du bilan technique indiquent :
- 29 190 336 identifiants `cle_mesure` distincts.
- Aucune valeur nulle pour `cle_mesure`.
- 13 261 206 valeurs `q` manquantes (45,43 %).
- 12 507 792 valeurs `k` manquantes (42,85 %).
- 12 507 781 états du trafic « Inconnu » (42,85 %).
- 320 900 mesures sans géométrie de référence (environ 1,10 %).

Les valeurs manquantes de débit et de densité ont été conservées comme valeurs manquantes. Elles ne doivent pas être remplacées par zéro.

## Rattachement au référentiel routier
2 988 tronçons distincts sont présents dans les mesures, dont 2 950 retrouvés dans le référentiel. Les 38 tronçons non retrouvés ont été identifiés et conservés dans la table de faits.

## Associations spatiales et temporelles
Les mesures horaires ont été rapprochées des tronçons, des emprises de chantiers et des événements. Les associations rapportées sont :
- Trafic / chantiers à Paris : 852 867 associations.
- Trafic / chantiers perturbants : 225 476 associations.
- Trafic / événements : 195 288 associations.

Une intersection spatiale ou une proximité, même combinée à une compatibilité temporelle, ne démontre pas à elle seule que la perturbation a causé une congestion.

## Limites des sources
- Les emprises de chantiers à Paris représentent un état courant et ne constituent pas un historique exhaustif de tous les chantiers terminés.
- Les chantiers perturbants ne couvrent pas nécessairement tous les travaux ou tous les axes.
- La couverture historique des événements dépend des données disponibles au moment de l'extraction.
- Les tables de liaison contiennent des associations multiples : adapter les agrégations pour éviter les doubles comptages.

## Point technique à vérifier
Le bilan technique du 3 décembre 2026 indiquait que les trois tables de liaison avaient été exportées sans la colonne `cle_date`. Le modèle a depuis été intégré dans Databricks et Power BI ; il reste à confirmer que cette clé a été ajoutée dans la version finale des tables Delta.

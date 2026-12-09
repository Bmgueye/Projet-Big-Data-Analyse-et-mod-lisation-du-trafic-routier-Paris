# Préparer l'environnement de travail

Les traitements principaux ont été réalisés dans Google Colab et Databricks. Ce dépôt documente le projet et accueillera progressivement les notebooks et scripts réellement utilisés.

## Environnement Python local
Créer un environnement virtuel :

```bash
python -m venv .venv
```

Sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

Sous macOS / Linux :

```bash
source .venv/bin/activate
```

Installer les dépendances indicatives :

```bash
pip install -r requirements.txt
```

Les versions exactes doivent être reprises depuis les environnements Colab et Databricks qui ont servi aux traitements.

## Secrets et connexions
- Utiliser les secrets Google Colab pour MongoDB Atlas.
- Utiliser le gestionnaire de secrets Databricks ou des variables d'environnement pour les accès Databricks.
- Ne jamais inscrire un mot de passe, token ou URI de connexion dans un notebook versionné.
- Le fichier `.env.example` est un modèle sans secrets réels.

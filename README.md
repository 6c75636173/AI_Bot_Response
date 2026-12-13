# Bot Discord à réponses locales

Ce projet propose un bot Discord qui répond à une commande slash grâce à une
liste de réponses locales. Il ne fait appel ni à une intelligence artificielle,
ni à une API externe pour générer ses réponses.

La commande `/demande` analyse les mots présents dans votre question, puis
sélectionne une réponse aléatoire dans la catégorie correspondante. Si aucun
mot-clé n'est reconnu, le bot utilise la catégorie `defaut`.

## Fonctionnement

- Une commande slash `/demande` avec un paramètre `question`
- Une détection des mots-clés depuis le fichier `config.json`
- Une sélection aléatoire parmi plusieurs réponses prédéfinies
- Une réponse par défaut lorsqu'aucune catégorie ne correspond
- Une synchronisation automatique des commandes Discord au démarrage

Les réponses sont configurables sans modifier le code Python. Le fichier
`personnalite.txt` n'est pas utilisé par le bot actuel.

## Prérequis

- Windows, macOS ou Linux
- Python 3.10 ou une version plus récente
- Un compte Discord
- Un serveur Discord dont vous possédez ou administrez les paramètres

## 1. Créer l'application Discord

1. Ouvrez le portail développeur Discord :
   https://discord.com/developers/applications
2. Sélectionnez **New Application**, puis donnez un nom à votre application.
3. Dans l'onglet **Bot**, sélectionnez **Reset Token** et copiez le jeton.
4. Conservez ce jeton en sécurité : il permet de contrôler votre bot.
5. Dans l'onglet **OAuth2 > URL Generator**, sélectionnez les scopes
   `bot` et `applications.commands`.
6. Accordez au minimum les permissions suivantes :
   - `Send Messages`
   - `Use Slash Commands`
7. Ouvrez l'URL générée et invitez le bot sur votre serveur.

Aucune « Privileged Gateway Intent » n'est nécessaire pour ce projet.

## 2. Installer le projet

Depuis le dossier du projet, créez puis activez un environnement virtuel.

### Windows - PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows - Invite de commandes

```bat
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS ou Linux

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Configurer les fichiers locaux

Copiez le modèle de configuration du jeton :

### Windows - PowerShell

```powershell
Copy-Item .env.exemple .env
Copy-Item config.json.exemple config.json
```

### macOS ou Linux

```bash
cp .env.exemple .env
cp config.json.exemple config.json
```

Ouvrez ensuite le fichier `.env` et remplacez la valeur du modèle par votre jeton
Discord :

```env
DISCORD_TOKEN="votre_token_discord"
```

Ne placez jamais votre jeton dans `bot.py`, dans `config.json.exemple` ou dans
un autre fichier partagé. Les fichiers `.env` et `config.json` sont ignorés par
Git afin de réduire les risques de divulgation du jeton.

## 4. Lancer le bot

Depuis l'environnement virtuel actif, lancez :

```bash
python bot.py
```

Au démarrage, le bot charge `config.json`, synchronise la commande `/demande`,
puis se connecte à Discord.

Vous pouvez ensuite taper :

```text
/demande question:Votre question
```

Sous Visual Studio Code, vous pouvez également utiliser la configuration
**Lancer le bot Discord** disponible dans le dossier `.vscode`.

Pour arrêter le bot, utilisez `Ctrl+C` dans le terminal.

## Personnaliser les réponses

Votre configuration personnalisée se trouve dans `config.json`.

La section `declencheurs` associe une catégorie à une liste de mots-clés :

```json
{
  "declencheurs": {
    "salutation": ["bonjour", "bonsoir", "salut"]
  }
}
```

La section `reponses` associe cette catégorie à une liste non vide de phrases :

```json
{
  "reponses": {
    "salutation": [
      "Bonjour, comment puis-je vous aider ?",
      "Heureux de vous accueillir."
    ]
  }
}
```

Chaque catégorie présente dans `declencheurs` doit avoir une catégorie
correspondante dans `reponses`. La catégorie `defaut` est obligatoire : elle est
utilisée lorsque aucun mot-clé n'est trouvé.

Si plusieurs catégories correspondent à une question, le bot utilise la première
catégorie rencontrée dans `declencheurs`.

Pour partager une configuration générale sans vos données personnelles, modifiez
`config.json.exemple` plutôt que `config.json`.

## Dépannage

### `DISCORD_TOKEN est manquant dans le fichier .env`

Vérifiez les points suivants :

- Le fichier `.env` existe à la racine du projet.
- La variable est écrite sous la forme `DISCORD_TOKEN="votre_token"`.
- Vous avez lancé le bot depuis le bon dossier.
- Vous avez enregistré le fichier après modification.

### `Fichier .../config.json introuvable`

Copiez `config.json.exemple` vers `config.json`, puis relancez le bot.

### `Categories de reponses manquantes dans la configuration`

Ajoutez dans `reponses` toutes les catégories déclarées dans `declencheurs`,
ainsi que la catégorie `defaut`.

### La commande `/demande` n'apparaît pas

Attendez quelques instants après le démarrage, vérifiez que le bot possède la
permission d'utiliser les commandes slash, puis vérifiez que le bot a été invité
dans le serveur avec le scope `applications.commands`.

## Sécurité

- Ne partagez jamais le fichier `.env`.
- Ne publiez pas votre jeton Discord dans les issues, captures d'écran ou
  fichiers de démonstration.
- Si votre jeton a été exposé, réinitialisez-le depuis l'onglet **Bot** du
  portail développeur.
- Ne commitez ni `.env`, ni `config.json` si votre configuration contient des
  données sensibles.

## Structure du projet

```text
bot.py                  Programme principal du bot
config.json.exemple     Modèle de configuration des mots-clés et réponses
config.json             Configuration locale utilisée par le bot
.env.exemple            Modèle du fichier contenant le jeton Discord
.env                    Jeton Discord local, fichier à ne pas partager
personnalite.txt        Ancien fichier de personnalité, actuellement inutilisé
requirements.txt        Dépendances Python
README.md               Présente la documentation du projet
```

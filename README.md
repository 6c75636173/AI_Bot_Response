# Bot Discord à réponses locales

Un bot Discord avec une commande `/demande`. Il choisit une réponse parmi des
phrases écrites dans le code, selon des mots-clés. Il ne fait appel à aucune IA
ni API externe pour répondre : les questions qui ne correspondent pas aux règles
reçoivent une réponse par défaut.

## Étapes d'installation

### 1. Créer le bot Discord
1. Va sur https://discord.com/developers/applications
2. "New Application" → donne-lui un nom
3. Onglet "Bot" → "Reset Token" → copie le token (à garder secret)
4. Dans "Privileged Gateway Intents", rien à activer pour ce bot basique
5. Onglet "OAuth2" → "URL Generator" :
   - Scopes : `bot`, `applications.commands`
   - Permissions : `Send Messages`, `Use Slash Commands`
   - Copie l'URL générée et ouvre-la pour inviter le bot sur ton serveur

### 2. Installer les dépendances
```bash
cd AI_Bot_Response
python3 -m venv venv
source venv/bin/activate   # sous Windows : venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Préparer les fichiers de configuration
Copie les modèles, puis ajoute ton token Discord uniquement dans `.env` :
```env
DISCORD_TOKEN=remplace_par_ton_token_discord
```

Depuis un terminal Bash :
```bash
cp .env.exemple .env
cp config.json.exemple config.json
```

Depuis PowerShell sous Windows :
```powershell
Copy-Item .env.exemple .env
Copy-Item config.json.exemple config.json
```

Les fichiers `.env` et `config.json` sont ignorés par Git. Ne partage jamais
ton token Discord et ne le mets pas dans les fichiers `.exemple`.

### 4. Lancer le bot
```bash
python bot.py
```

Sur Discord, tape `/demande` suivi de ta question.

## Modifier les réponses et le personnage
Modifie ton fichier local `config.json` : `declencheurs` associe des mots-clés
à une catégorie et `reponses` contient les phrases correspondantes. Chaque
catégorie de déclencheurs doit avoir une catégorie de réponses du même nom. La
catégorie `defaut` sert quand aucun mot-clé ne correspond.

Pour partager une configuration de départ, modifie `config.json.exemple` sans
y mettre de secret. Le fichier `personnalite.txt` n'est plus utilisé par le bot.

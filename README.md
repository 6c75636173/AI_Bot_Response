# Bot Discord IA - Version basique 

Un bot avec une seule commande `/demande` qui répond avec une personnalité définie,
via l'API gratuite de Groq.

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

### 2. Créer une clé Groq (gratuite)
1. Va sur https://console.groq.com/keys
2. Crée un compte, génère une clé API

### 3. Installer les dépendances
```bash
cd discord-bot-ia
python3 -m venv venv
source venv/bin/activate   # sous Windows : venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Configurer les clés
Copie `.env.example` en `.env` et remplis avec ton token Discord et ta clé Groq :
```bash
cp .env.example .env
```

### 5. Lancer le bot
```bash
python bot.py
```

Sur Discord, tape `/demande` suivi de ta question. La première fois, ça peut
prendre une minute avant que la commande apparaisse (le temps que Discord
synchronise les commandes slash).

## Personnaliser la personnalité
Modifie la variable `SYSTEM_PROMPT` en haut de `bot.py`. C'est ce texte qui
définit le ton, le style et le caractère des réponses.

## Aller plus loin (idées)
- Ajouter une mémoire de conversation par utilisateur
- Limiter le nombre de requêtes par personne (anti-spam)
- Changer de modèle Groq (voir https://console.groq.com/docs/models)
- Héberger le bot en continu sur ton serveur (avec `systemd` ou `pm2` par ex.)

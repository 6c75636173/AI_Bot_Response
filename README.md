# Bot Discord IA - Version basique (100% gratuit avec Gemini)

Un bot avec une seule commande `/demande` qui répond avec une personnalité définie,
via l'API gratuite de Google Gemini.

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

### 2. Créer une clé Gemini (gratuite)
1. Va sur https://aistudio.google.com/app/apikey
2. Connecte-toi avec un compte Google
3. Clique sur "Create API key"

Le tier gratuit de Gemini permet un usage courant sans carte bancaire à
fournir. Pour un bot perso avec une seule commande, tu resteras largement
dans les limites gratuites.

### 3. Installer les dépendances
```bash
cd discord-bot-ia
python3 -m venv venv
source venv/bin/activate   # sous Windows : venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Configurer les clés
Copie `.env.example` en `.env` et remplis avec ton token Discord et ta clé Gemini :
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
La personnalité n'est plus dans le code : elle est dans le fichier
`personnalite.txt`, à côté de `bot.py`. Ouvre-le, modifie ce que tu veux
(identité, ton, règles, exemples), sauvegarde. Le bot relit ce fichier à
chaque question posée avec `/demande` — pas besoin de redémarrer le bot
pour que le changement prenne effet.

Le fichier fourni contient un exemple de profil "professeur de lycée".
Structure recommandée si tu veux en créer un nouveau ou le modifier :
- IDENTITÉ : qui est le personnage
- TON ET STYLE : façon de parler, longueur des réponses, tutoiement/vouvoiement
- CARACTÈRE : 2-3 traits dominants
- CE QUE TU SAIS : connaissances et limites du personnage
- RÈGLES DE COMPORTEMENT : ce qu'il refuse de faire, comment il réagit
- EXEMPLE : une paire question/réponse dans le bon ton (très efficace pour
  ancrer le style)

## Aller plus loin (idées)
- Ajouter une mémoire de conversation par utilisateur
- Limiter le nombre de requêtes par personne (anti-spam)
- Héberger le bot en continu sur ton serveur (avec `systemd` ou `pm2` par ex.)
- Si tu dépasses un jour le quota gratuit, tu peux passer sur un modèle payant
  Gemini ou repasser sur Groq
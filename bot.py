import json
import os
import random
import re

import discord
from discord import app_commands
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

if not DISCORD_TOKEN:
    raise RuntimeError("DISCORD_TOKEN est manquant dans le fichier .env")

CONFIG_PATH = os.path.join(BASE_DIR, "config.json")


def charger_configuration():
    try:
        with open(CONFIG_PATH, encoding="utf-8") as fichier:
            configuration = json.load(fichier)
    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"Fichier {CONFIG_PATH} introuvable. Copiez config.json.exemple en config.json."
        ) from error

    if not isinstance(configuration, dict):
        raise ValueError("La configuration doit etre un objet JSON.")

    declencheurs = configuration.get("declencheurs")
    reponses = configuration.get("reponses")
    if not isinstance(declencheurs, dict) or not isinstance(reponses, dict):
        raise ValueError("La configuration doit contenir les objets 'declencheurs' et 'reponses'.")

    if any(
        not isinstance(categorie, str)
        or not isinstance(mots, list)
        or not all(isinstance(mot, str) for mot in mots)
        for categorie, mots in declencheurs.items()
    ):
        raise ValueError("Chaque declencheur doit associer une categorie a une liste de mots.")

    if any(
        not isinstance(categorie, str)
        or not isinstance(phrases, list)
        or not phrases
        or not all(isinstance(phrase, str) for phrase in phrases)
        for categorie, phrases in reponses.items()
    ):
        raise ValueError("Chaque reponse doit associer une categorie a une liste non vide de phrases.")

    categories_manquantes = set(declencheurs) - set(reponses)
    if categories_manquantes or "defaut" not in reponses:
        manquantes = sorted(categories_manquantes | ({"defaut"} - set(reponses)))
        raise ValueError(
            "Categories de reponses manquantes dans la configuration : "
            + ", ".join(manquantes)
        )

    return {categorie: set(mots) for categorie, mots in declencheurs.items()}, reponses


DECLENCHEURS, REPONSES = charger_configuration()


def choisir_reponse(question: str) -> str:
    mots = set(re.findall(r"\w+", question.casefold()))

    for categorie, declencheurs in DECLENCHEURS.items():
        if mots.intersection(declencheurs):
            return random.choice(REPONSES[categorie])

    return random.choice(REPONSES["defaut"])

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="demande", description="Pose une question au personnage")
@app_commands.describe(question="Ta question")
async def demande(interaction: discord.Interaction, question: str):
    await interaction.response.send_message(choisir_reponse(question))


@client.event
async def on_ready():
    await tree.sync()
    print(f"Connecté en tant que {client.user}")


client.run(DISCORD_TOKEN)
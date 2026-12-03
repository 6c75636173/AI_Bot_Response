import os
import discord
from discord import app_commands
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not DISCORD_TOKEN:
    raise RuntimeError("DISCORD_TOKEN est manquant dans le fichier .env")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY est manquante dans le fichier .env")

# ---- Personnalité du bot : chargée depuis un fichier local ----
PERSONNALITE_PATH = os.path.join(os.path.dirname(__file__), "personnalite.txt")


def charger_personnalite():
    """Lit le fichier de personnalité à chaque appel, pour pouvoir
    le modifier sans redémarrer le bot."""
    with open(PERSONNALITE_PATH, "r", encoding="utf-8") as f:
        return f.read()
# -----------------------------------------------------------------

gemini_client = genai.Client(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="demande", description="Pose une question au personnage")
@app_commands.describe(question="Ta question")
async def demande(interaction: discord.Interaction, question: str):
    await interaction.response.defer()  # laisse le temps de générer la réponse

    try:
        system_prompt = charger_personnalite()
        result = gemini_client.models.generate_content(
            model="gemini-3.6-flash",  # modèle actuel, gratuit via AI Studio (quota généreux)
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.8,
                max_output_tokens=500,
                thinking_config=types.ThinkingConfig(thinking_level="minimal"),
            ),
        )
        reponse = result.text
    except Exception as e:
        reponse = f"Erreur en générant la réponse : {e}"

    await interaction.followup.send(reponse)


@client.event
async def on_ready():
    await tree.sync()
    print(f"Connecté en tant que {client.user}")


client.run(DISCORD_TOKEN)
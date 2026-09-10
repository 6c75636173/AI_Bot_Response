import os 
import discord
from discord import app_commands
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ---- Personnalité du bot : modifie ce texte pour changer son caractère ----
SYSTEM_PROMPT = (
    "Tu es un vieux gardien bourru mais attachant. "
    "Tu réponds toujours en français, en phrases courtes et simples. "
    "Tu es direct, un peu sec, mais tu aides quand même. "
    "Ne fais jamais de réponse trop longue, 2 à 4 phrases maximum."
)
# ---------------------------------------------------------------------------

groq_client = Groq(api_key=GROQ_API_KEY)

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="demande", description="Pose une question au personnage")
@app_commands.describe(question="Ta question")
async def demande(interaction: discord.Interaction, question: str):
    await interaction.response.defer()  # laisse le temps de générer la réponse

    try:
        completion = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",  # modèle gratuit et rapide sur Groq
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question},
            ],
            temperature=0.8,
            max_tokens=200,
        )
        reponse = completion.choices[0].message.content
    except Exception as e:
        reponse = f"Erreur en générant la réponse : {e}"

    await interaction.followup.send(reponse)


@client.event
async def on_ready():
    await tree.sync()
    print(f"Connecté en tant que {client.user}")


client.run(DISCORD_TOKEN)

import discord
from discord.ext import commands
from config import token
from logic import Pokemon

# Configurando as intenções (intents) para o bot
intents = discord.Intents.default()  # Obtendo as configurações padrão
intents.messages = True              # Permitindo que o bot processe mensagens
intents.message_content = True       # Permitindo que o bot leia o conteúdo das mensagens
intents.guilds = True                # Permitindo que o bot trabalhe com servidores (guilds)

# Criando um bot com um prefixo de comando definido e intenções ativadas
bot = commands.Bot(command_prefix='!', intents=intents)

# Um evento que é acionado quando o bot está pronto para ser executado
@bot.event
async def on_ready():
    print(f'Conectado como {bot.user.name}')  # Exibe o nome do bot no console

# O comando '!go'
@bot.command()
async def go(ctx):
    author = ctx.author.name  # Obtendo o nome do autor da mensagem
    # Verifica se o usuário já possui um Pokémon. Se não, então...
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)  # Criando um novo Pokémon
        await ctx.send(await pokemon.info())  # Enviando informações sobre o Pokémon
        image_url = await pokemon.show_img()  # Obtendo a URL da imagem do Pokémon
        if image_url:
            embed = discord.Embed()  # Criando uma mensagem embed
            embed.set_image(url=image_url)  # Configurando a imagem do Pokémon
            await ctx.send(embed=embed)  # Enviando uma mensagem embed com uma imagem
        else:
            await ctx.send("Falha ao carregar a imagem do Pokémon.")
    else:
        await ctx.send("Você já criou seu próprio Pokémon.")  # Mensagem exibida se um Pokémon já foi criado
# Executando o bot
bot.run(token)
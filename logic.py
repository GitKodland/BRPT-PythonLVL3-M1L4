import aiohttp  # Uma biblioteca para requisições HTTP assíncronas
import random

class Pokemon:
    pokemons = {}
    # Inicialização do objeto (construtor)
    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = random.randint(1, 1000)
        self.name = None
        if pokemon_trainer not in Pokemon.pokemons:
            Pokemon.pokemons[pokemon_trainer] = self
        else:
            self = Pokemon.pokemons[pokemon_trainer]

    async def get_name(self):
        # Um método assíncrono para obter o nome de um Pokémon via PokeAPI
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # URL da API para a requisição
        async with aiohttp.ClientSession() as session:  # Abrindo uma sessão HTTP
            async with session.get(url) as response:  # Enviando uma requisição GET
                if response.status == 200:
                    data = await response.json()  # Recebendo e decodificando a resposta JSON
                    return data['forms'][0]['name']  # Retornando o nome do Pokémon
                else:
                    return "Pikachu"  # Retorna o nome padrão se a requisição falhar

    async def info(self):
        # Um método que retorna informações sobre o Pokémon
        if not self.name:
            self.name = await self.get_name()  # Obtendo um nome se ele ainda não foi carregado
        return f"O nome do seu Pokémon: {self.name}"  # Retornando a string com o nome do Pokémon

    async def show_img(self):
        # Um método assíncrono para recuperar a URL da imagem de um Pokémon via PokeAPI
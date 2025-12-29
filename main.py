import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'some_trainer_token'
HEADER = {'Content-type' : 'application/json', 'trainer_token' : TOKEN}

create_body = {
    "name": "Random pok",
    "photo_id": -1
}

change_name_body = {
    "pokemon_id": "901012",
    "name": "Permentum non lectus id",
    "photo_id": 646
}

catch_body = {
    "pokemon_id": "901011"
}

create_response = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = create_body)
print(create_response.text)

change_name_response = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = change_name_body)
print(change_name_response.text)

catch_response = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = catch_body)
print(catch_response.text)
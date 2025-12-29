import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TRAINER_ID = '49614'

def test_trainers_status_code():
    response = requests.get(url = f'{URL}/trainers')
    assert response.status_code == 200

def test_my_trainer_name_in_list():
    my_trainer_response = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert my_trainer_response.json()["data"][0]["trainer_name"] == 'Chrispy'

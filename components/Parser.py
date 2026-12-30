import requests
import os
import sys
import pycountry
from dotenv import load_dotenv
from valid import ApiResponse
from pydantic import ValidationError

class FootballParser:
    def __init__(self, season: int, country_name= None, league_name = None, club_name = None):
        self.country = country_name
        self.league = league_name
        self.club = club_name

        try:
            self.season = int(season)
        except Exception:
            raise ValueError('Season should be a number.\nPlease try again')

        load_dotenv()
        self.key = os.getenv('API_KEY')
        self.headers = {
                'x-apisports-key': self.key
            }
        if self.country is not None and self.country != "":
            try:
                pycountry.countries.lookup(self.country)
            except LookupError:
                print('There is no such country.\nTry again please')
                sys.exit()


        if not self.key:
            raise ValueError("Переменная API_KEY не найдена в .env")

        if self.country is None and self.league is None and self.club is None:
            print('You did not insert any data.\nTry again please')

    def get_league_id(self):
            try:
                params = {
                    'name': self.league,
                    'season': self.season,
                    'country': self.country
                }

                res1 = requests.get('https://v3.football.api-sports.io/leagues',
                                    headers=self.headers,
                                    params=params
                                    ).json()
                return res1['response'][0]['league']['id']
            except Exception:
                raise ValueError('The country does not exist')

    def get_club_id(self):
        params_club = {
            'search': self.club.strip()
        }

        res2 = requests.get('https://v3.football.api-sports.io/teams',
                            headers=self.headers,
                            params=params_club
                            ).json()
        return res2['response'][0]['team']['id']

    def get(self):
            if self.club is None:
                league_id = self.get_league_id()
                if league_id is None:
                    raise ValueError('League not found')
                params = {
                        'league': league_id,
                        'season': self.season,
                        'status': 'FT'
                    }
            elif self.club is not None:
                club_id = self.get_club_id()
                if club_id is None:
                    raise ValueError('Club not found')
                params = {
                    'team': club_id,
                    'season': self.season
                }

            res = requests.get('https://v3.football.api-sports.io/fixtures',
                               headers = self.headers,
                               params = params
                               )
            json = res.json()
            try:
                ApiResponse.model_validate(json)
            except ValidationError:
                print('An error in the data from football-api')

            for match in json.get('response', []):
                date = match['fixture']['date'][:10]
                home = match['teams']['home']['name']
                away = match['teams']['away']['name']
                score_h = match['goals']['home']
                score_a = match['goals']['away']
                print(f"[{date}] {home} {score_h}:{score_a} {away}")

# parser = FootballParser(2024, 'Spain', 'La Liga')
# parser.get()








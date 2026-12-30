from Parser import FootballParser
from valid import ParamsCheck
print('Description:\nThis parser can find all the matches of a definite football club or leagues\nMandatories insertions:\nseason and a league name or a club\nYou can use the Latin language only\n')
arr = {
    'season': input('Insert a season (ex. "2024" - if a season is 2024/2025 you insert 2024): '),
    'country': input('Insert a country: '),
    'league': input('Insert a league name: '),
    'club': input('Insert a club name: ')
}
di = ParamsCheck(data = arr)

parser = FootballParser(di.data['season'], di.data['country'], di.data['league'], di.data['club'])
parser.get()
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="etoile64",
        database="tesfootapi"
    )

def test():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM football_fixtures
        WHERE league_id = 61
	    AND match_date <= '2023-12-31 23:59:59.000000'
        AND (home_team_name = 'Lyon' OR away_team_name = 'Lyon');
    """)

    results = cursor.fetchall()
    return results

def bigfiveName():
    return [team['team'] for team in classement if team['rank'] <= 5]


classement = [
    {'rank': 1,  'team': 'Paris Saint Germain', 'points': 40, 'wins': 12, 'draws': 4, 'losses': 1},
    {'rank': 2,  'team': 'Nice',                'points': 35, 'wins': 10, 'draws': 5, 'losses': 2},
    {'rank': 3,  'team': 'Monaco',              'points': 33, 'wins': 10, 'draws': 3, 'losses': 4},
    {'rank': 4,  'team': 'Stade Brestois 29',   'points': 31, 'wins': 9,  'draws': 4, 'losses': 4},
    {'rank': 5,  'team': 'Lille',               'points': 28, 'wins': 7,  'draws': 7, 'losses': 3},
    {'rank': 6,  'team': 'Marseille',           'points': 27, 'wins': 7,  'draws': 6, 'losses': 4},
    {'rank': 7,  'team': 'Lens',                'points': 26, 'wins': 7,  'draws': 5, 'losses': 5},
    {'rank': 8,  'team': 'Reims',               'points': 26, 'wins': 8,  'draws': 2, 'losses': 7},
    {'rank': 9,  'team': 'Strasbourg',          'points': 23, 'wins': 6,  'draws': 5, 'losses': 6},
    {'rank': 10, 'team': 'Rennes',              'points': 19, 'wins': 4,  'draws': 7, 'losses': 6},
    {'rank': 11, 'team': 'Montpellier',         'points': 19, 'wins': 4,  'draws': 7, 'losses': 6},
    {'rank': 12, 'team': 'LE Havre',            'points': 19, 'wins': 4,  'draws': 7, 'losses': 6},
    {'rank': 13, 'team': 'Nantes',              'points': 18, 'wins': 5,  'draws': 3, 'losses': 9},
    {'rank': 14, 'team': 'Lyon',                'points': 16, 'wins': 4,  'draws': 4, 'losses': 9},
    {'rank': 15, 'team': 'Metz',                'points': 16, 'wins': 4,  'draws': 4, 'losses': 9},
    {'rank': 16, 'team': 'Toulouse',            'points': 14, 'wins': 2,  'draws': 8, 'losses': 7},
    {'rank': 17, 'team': 'Lorient',             'points': 12, 'wins': 2,  'draws': 6, 'losses': 9},
    {'rank': 18, 'team': 'Clermont Foot',       'points': 11, 'wins': 2,  'draws': 5, 'losses': 10}
]

def test2():
    bigFiveNames = bigfiveName()  # ['Paris Saint Germain', 'Nice', 'Monaco', 'Stade Brestois 29', 'Lille']
    data = test()                  # tous les matchs de Lyon
    team_name = 'Lyon'

    bigFiveData = [
        match for match in data
        if (
            (match['home_team_name'] == team_name and match['away_team_name'] in bigFiveNames) or
            (match['away_team_name'] == team_name and match['home_team_name'] in bigFiveNames)
        )
    ]

    return [bigFiveData[2]['away_team_name'], bigFiveData[2]['home_team_name']]  # retourne tous les matchs filtrés

print(test2())
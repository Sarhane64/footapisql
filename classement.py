import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="etoile64",
        database="tesfootapi"
    )

def build_classement():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # On récupère les matchs avant fin décembre 2023
    cursor.execute("""
        SELECT home_team_name, away_team_name, goals_home, goals_away, match_date
        FROM football_fixtures
        WHERE league_id = 61
          AND match_date <= '2023-12-31 23:59:59.000000'
          AND goals_home IS NOT NULL
          AND goals_away IS NOT NULL
    """)

    results = cursor.fetchall()
    classement = {}

    for match in results:
        home = match["home_team_name"]
        away = match["away_team_name"]
        gh = match["goals_home"]
        ga = match["goals_away"]

        # init si l'équipe n'existe pas encore
        for team in [home, away]:
            if team not in classement:
                classement[team] = {"points": 0, "played": 0, "wins": 0, "draws": 0, "losses": 0, "goals_for": 0, "goals_against": 0}

        classement[home]["played"] += 1
        classement[away]["played"] += 1
        classement[home]["goals_for"] += gh
        classement[home]["goals_against"] += ga
        classement[away]["goals_for"] += ga
        classement[away]["goals_against"] += gh

        if gh > ga:  # victoire domicile
            classement[home]["points"] += 3
            classement[home]["wins"] += 1
            classement[away]["losses"] += 1
        elif gh < ga:  # victoire extérieur
            classement[away]["points"] += 3
            classement[away]["wins"] += 1
            classement[home]["losses"] += 1
        else:  # match nul
            classement[home]["points"] += 1
            classement[away]["points"] += 1
            classement[home]["draws"] += 1
            classement[away]["draws"] += 1

    # on trie le classement
    sorted_classement = sorted(
        classement.items(),
        key=lambda x: (x[1]["points"], x[1]["goals_for"] - x[1]["goals_against"]),
        reverse=True
    )

    cursor.close()
    conn.close()
    return sorted_classement


def save_classement_to_file(filename="classement_decembre_2023.py"):
    table = build_classement()
    
    classement_obj = [
        {
            "rank": i + 1,
            "team": team,
            "points": stats["points"],
            "wins": stats["wins"],
            "draws": stats["draws"],
            "losses": stats["losses"]
        }
        for i, (team, stats) in enumerate(table)
    ]
    
    # Générer le contenu Python
    py_content = "CLASSEMENT = " + repr(classement_obj) + "\n"
    
    # Écrire dans un fichier .py
    with open(filename, "w", encoding="utf-8") as f:
        f.write(py_content)
    
    print(f"Classement sauvegardé dans le fichier Python '{filename}'")



if __name__ == "__main__":
    save_classement_to_file()


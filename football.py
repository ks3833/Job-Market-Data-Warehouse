import random

def simulate_match(team1, team2, strengths):
    score1 = random.randint(0, strengths[team1])
    score2 = random.randint(0, strengths[team2])
    return score1, score2

def initialize_table(teams):
    return {team: {"Points": 0, "GF": 0, "GA": 0} for team in teams}

def update_table(table, team1, team2, score1, score2):
    table[team1]["GF"] += score1
    table[team1]["GA"] += score2
    table[team2]["GF"] += score2
    table[team2]["GA"] += score1
    if score1 > score2:
        table[team1]["Points"] += 3
    elif score1 < score2:
        table[team2]["Points"] += 3
    else:
        table[team1]["Points"] += 1
        table[team2]["Points"] += 1

def run_tournament(teams):
    strengths = {team: random.randint(2, 5) for team in teams}
    table = initialize_table(teams)
    print("⚽ Football Tournament Results ⚽")
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            score1, score2 = simulate_match(teams[i], teams[j], strengths)
            print(f"{teams[i]} {score1} - {score2} {teams[j]}")
            update_table(table, teams[i], teams[j], score1, score2)
    sorted_table = sorted(table.items(), key=lambda x: x[1]["Points"], reverse=True)
    print("\n🏆 Final Standings 🏆")
    print("{:<12} {:<8} {:<5} {:<5}".format("Team", "Points", "GF", "GA"))
    for team, stats in sorted_table:
        print("{:<12} {:<8} {:<5} {:<5}".format(team, stats["Points"], stats["GF"], stats["GA"]))

if __name__ == "__main__":
    teams = ["Brazil", "Germany", "Argentina", "Portugal"]
    run_tournament(teams)

import random

class Player:

    def __init__(self, name):

        self.name = name
        self.series = []
        self.round_number = 0
        self.secret_number = None
        self.guesses = []
        self.attempts_left = 0
        self.wins = 0
        self.losses = 0
        self.round_status = None
        self.series_status = None
        self.level = None
        self.max_luck = None
        self.attempts = None

    def add_series(self, series):
        self.series.append(series)

    def to_dict(self):

        return {
            "name": self.name,
            "series": [s.to_dict() for s in self.series]
        }

    def get_stats(self):

        total_series = len(self.series)

        wins = sum(
            1 for s in self.series
            if s.result == "series_win"
        )
        losses = sum(
            1 for s in self.series
            if s.result == "series_lose"
        )
        winrate = (
                wins / total_series * 100
                if total_series > 0 else 0
        )
        return {
            "total_series": total_series,
            "wins": wins,
            "losses": losses,
            "winrate": winrate
        }

class Series:

    def __init__(self,level, rounds, wins, losses, result):

        self.level = level
        self.rounds = rounds
        self.wins = wins
        self.losses = losses
        self.result = result

    def to_dict(self):

        return {
            "level": self.level,
            "rounds": self.rounds,
            "wins": self.wins,
            "losses": self.losses,
            "result": self.result
        }

def build_stats_text(stats):

    if stats["total_series"] == 0:

        return "\nУ игрока пока нет сыгранных серий."

    return (
        f"\nВсего серий: {stats['total_series']}\n"
        f"\nПобед: {stats['wins']}"
        f"\nПоражений: {stats['losses']}"
        f"\n--------------------------------"
        f"\nПроцент побед: {int(stats['winrate'])}%"
        f"\n--------------------------------"
    )

def create_player(players, player_name):

    new_player = Player(player_name)
    players.append(new_player)

    return new_player

def get_players_list(players):

    players_list = "\n".join(
        [f"{i}. {p.name}" for i, p in enumerate(players, 1)]
    )
    return players_list

def select_player(players, choice):

    if not players:
        return False, None, "empty_players"

    if choice < 1 or choice > len(players):
        return False, None, "invalid_choice"

    player = players[choice - 1]

    return True, player, None

def choose_level(player, level):

    try:

        player.level = int(level)

        if player.level == 1:
            player.max_luck = 10
            player.attempts = 3
            return True, None, None

        elif player.level == 2:
            player.max_luck = 50
            player.attempts = 4
            return True, None, None

        elif player.level == 3:
            player.max_luck = 100
            player.attempts = 5
            return True, None, None

        else:
            return False, None, "level_out_of_range"

    except ValueError:
        return False, None, "invalid_level"

def get_number(player, number):

    try:

        number = int(number)

        if number < 1 or number > player.max_luck:
            return False, None, "number_out_of_range"

        return True, number, None

    except ValueError:
        return False, None, "invalid_number"

def start_series(player):

    player.wins = 0
    player.losses = 0
    player.series_status = None
    player.round_status = None
    player.round_number = 0

def state_round(player):

    player.attempts_left = player.attempts
    player.secret_number = random.randint(1, player.max_luck)
    player.guesses = []
    player.round_number += 1
    player.round_status = None

def play_step(player, number):

    player.guesses.append(number)

    if number == player.secret_number:
        return "win"

    player.attempts_left -= 1

    if number > player.secret_number:
        return "higher"

    return "lower"

def play_round(player, guess_number):

    status = play_step(player, guess_number)

    if status == "win":
        player.round_status = "round_win"

    elif player.attempts_left == 0:
        player.round_status = "round_lose"
        status = "lose"

    else:
        player.round_status = "continue"

    return player.round_status, status

def play_series(player):

    if player.round_status == "round_win":
        player.wins += 1

    elif player.round_status == "round_lose":
        player.losses += 1

    if player.wins == 3:
        player.series_status = "series_win"

    elif player.losses == 3:
        player.series_status = "series_lose"

    else:
        player.series_status = "continue"

    if player.series_status != "continue":

        series = Series(
            player.level,
            player.round_number,
            player.wins,
            player.losses,
            player.series_status
        )

        player.add_series(series)

def again_series(again):

    again = again.lower()

    if again == "да":
        series = True
        return True, series, None

    elif again == "нет":
        series = False
        return True, series, None

    else:
        return False, None, "invalid_again"

def next_step(step):

    step = step.lower()

    if step == "да":
        new_player = True
        return True, new_player, None

    elif step == "нет":
        new_player = False
        return True, new_player, None

    else:
        return False, None, "invalid_step"

def get_best_player(players):

    best_player = None
    best_winrate = 0

    for p in players:

        stats = p.get_stats()

        if stats["winrate"] > best_winrate:

            best_winrate = stats["winrate"]
            best_player = p

    return best_player, best_winrate

def get_history(players):

    history = []

    for p in players:

        player_data = {
            "name": p.name,
            "series": []
        }

        for i, s in enumerate(p.series, 1):

            player_data["series"].append({
                "series_number": i,
                "level": s.level,
                "rounds": s.rounds,
                "wins": s.wins,
                "losses": s.losses,
                "result": s.result
            })

        history.append(player_data)

    return history

from platform import system

from game import (
    Player,
    Series,
    build_stats_text,
    create_player,
    get_players_list,
    select_player,
    choose_level,
    get_number,
    start_series,
    state_round,
    play_round,
    play_series,
    again_series,
    next_step,
    get_best_player,
    get_history
)

from messages import (
    MESSAGES
)

from files import (
    save_results,
    load_results
)

players = load_results() or []
converted = []

for p in players:
    pl = Player(p["name"])
    pl.series = [Series(**s) for s in p.get("series", [])]
    converted.append(pl)

players = converted
app_running = True

while app_running:

    current_player = None

# Меню игры
    while True:

        print(MESSAGES["system"]["game_start"])
        print(MESSAGES["menu"]["choose_action"])

        action = input()

        if action == "1":

            player_name = input(
                MESSAGES["player"]["enter_name"]
            )

            player = create_player(players, player_name)

            print(
                MESSAGES["player"]["player_created"].format(
                    player_name=player.name
                )
            )

            current_player = player
            break

        elif action == "2":

            if not players:
                print(
                    MESSAGES["errors"]["empty_players"]
                )
                continue

            print(
                MESSAGES["player"]["choose_player"]
            )

            players_list = get_players_list(players)
            print(players_list)

            choice = input(
                MESSAGES["menu"]["choose_player_number"]
            )

            if not choice.isdigit():
                print(MESSAGES["errors"]["invalid_choice"])
                continue

            choice = int(choice)
            ok, player, error = select_player(players, choice)

            if not ok:
                print(MESSAGES["errors"][error])
                continue

            print(
                MESSAGES["player"]["player_selected"].format(
                    player_name=player.name
                )
            )

            current_player = player
            break

        elif action == "3":

            print(
                MESSAGES["system"]["game_exit"]
            )

            current_player = None
            break

        else:

            print(
                MESSAGES["errors"]["invalid_menu_input"]
            )

    if current_player is None:
        app_running = False
        break

# Выбор уровня
    while True:

        print(
            MESSAGES["level"]["choose_level"]
        )

        level = input()

        ok, _, error = choose_level(current_player, level)

        if not ok:
            print(
                MESSAGES["errors"][error]
            )
            continue

        print(
            MESSAGES["level"]["level_selected"].format(
                level=current_player.level
            )
        )
        break
    play_again = True

    while play_again:

        start_series(current_player)
# Цикл серии
        while True:

            state_round(current_player)

            print(
                MESSAGES["round"]["round_started"].format(
                    round_number=current_player.round_number
                )
            )
# Цикл раунда
            while True:

                number = input(
                    MESSAGES["game"]["enter_number"]
                )

                ok, number, error = get_number(current_player, number)

                if not ok:

                    if error == "number_out_of_range":

                        print(
                            MESSAGES["errors"][error].format(
                                max_luck=current_player.max_luck
                            )
                        )

                    else:
                        print(
                            MESSAGES["errors"][error]
                        )
                    continue

                round_status, status = play_round(current_player, number)

                if status == "lose":

                    print(
                        MESSAGES["game"]["lose"].format(
                            secret_number=current_player.secret_number
                        )
                    )

                elif status in ["higher", "lower"]:

                    print(
                        MESSAGES["game"][status].format(
                            attempts_left=current_player.attempts_left
                        )
                    )

                else:

                    print(
                        MESSAGES["game"][status]
                    )

                if round_status == "continue":
                    continue

                else:
                    break
# Обновление счета
            play_series(current_player)
# Итоги серии
            print(
                MESSAGES["series"]["series_score"].format(
                    wins=current_player.wins,
                    losses=current_player.losses
                )
            )

            if current_player.series_status == "continue":
                continue

            else:

                print(
                    MESSAGES["series"][current_player.series_status].format(
                        player_name=current_player.name
                    )
                )
                break
# Сохранение результатов
        to_save = [p.to_dict() for p in players]
        save_results(to_save)

# Повтор игры
        while True:

            again = input(
                MESSAGES["flow"]["again_series"]
            )

            ok, again, error = again_series(again)

            if not ok:

                print(MESSAGES["errors"][error])
                continue

            if again:
                break

            else:
                play_again = False
                break
    print(
        build_stats_text(
            current_player.get_stats()
        )
    )
# Новый игрок
    while True:

        step = input(
            MESSAGES["flow"]["next_step"]
        )

        ok, new_player, error = next_step(step)

        if not ok:

            print(
                MESSAGES["errors"][error]
            )
            continue

        if new_player:
            break

        else:
            app_running = False
            history = get_history(players)

            print(
                MESSAGES["history"]["history_players"]
            )

            for player in history:
                print(
                    MESSAGES["history"]["player_history"].format(
                        player_name=player["name"]
                    )
                )

                for series in player["series"]:
                    print(
                        MESSAGES["history"]["series_history"].format(
                            series_number=series["series_number"],
                            level=series["level"],
                            rounds=series["rounds"],
                            wins=series["wins"],
                            losses=series["losses"],
                            result=MESSAGES["series_results"][series["result"]
                            ]
                        )
                    )
            best_player, best_winrate = get_best_player(players)

            print(
                MESSAGES["history"]["best_player"].format(
                    player_name=best_player.name,
                    winrate=int(best_winrate)
                )
            )
            break
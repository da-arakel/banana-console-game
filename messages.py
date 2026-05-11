MESSAGES = {

    # system
    "system": {

        "game_start": (
            "\nПривет! Это игра Угадай число!"
        ),

        "game_exit": (
            "\nУдачи, приходи еще!"
        )
    },

    # menu
    "menu": {

        "choose_action": (
            "\nВыбери действия:"
            "\n1 - создать игрока"
            "\n2 - выбрать игрока"
            "\n3 - выйти из игры\n"
        ),

        "choose_player_number": (
            "\nВыберите игрока по номеру: "
        )
    },

    # player
    "player": {

        "enter_name": (
            "Как тебя зовут? "
        ),

        "player_created": (
            "\nДобро пожаловать, {player_name}!"
        ),

        "choose_player": (
            "\nВыберите игрока.\n"
            "\nДоступные игроки:\n"
        ),

        "player_selected": (
            "\nВы выбрали игрока: {player_name}"
        )
    },

    # errors
    "errors": {

        "empty_name": (
            "Введите имя игрока."
        ),

        "invalid_choice": (
            "Неверные данные!"
        ),

        "invalid_input": (
            "\nНеверные данные! Повторите попытку!"
        ),

        "invalid_level": (
            "Введите число."
        ),

        "level_out_of_range": (
            "Уровень вне диапазона."
        ),

        "invalid_number": (
            "\nНеверные данные! Повторите попытку!"
        ),

        "number_out_of_range": (
            "\nЧисло вне диапазона! Введи от 1 до {max_luck}."
        ),

        "invalid_menu_input": (
            "\nНеверный ввод. Попробуйте снова."
        ),
        "empty_players": (
            "Сначала создайте игрока."
        )
    },

    # level
    "level": {

        "choose_level": (
            "\nЯ загадаю число в зависимости от выбранного уровня сложности.\n"
            "\n1. Легкий (1-10, 3 попытки)"
            "\n2. Средний (1-50, 4 попытки)"
            "\n3. Сложный (1-100, 5 попыток)\n"
            "\nВыбери сложность."
        ),

        "level_selected": (
            "\nОтлично! Ты выбрал уровень {level} сложности."
            "\nА я загадал число! Теперь угадай его!"
        )
    },

    # game
    "game": {

        "enter_number": (
            "\nУгодай число!\n"
        ),

        "higher": (
            "\nЭто больше нужного числа! "
            "У тебя осталось попыток - {attempts_left}!"
        ),

        "lower": (
            "\nЭто меньше нужного числа! "
            "У тебя осталось попыток - {attempts_left}!"
        ),

        "win": (
            "\nПобеда! Ты угадал, поздравляю!"
        ),

        "lose": (
            "\nВсе попытки закончились! Ты проиграл!"
            "\nЗагаданное число было {secret_number}!"
        ),

        "guesses_history": (
            "\nИстория попыток: {guesses}"
        )
    },

    # round
    "round": {

        "round_started": (
            "\n----- Раунд {round_number} -----"
        ),

        "round_win": (
            "Раунд выигран."
        ),

        "round_lose": (
            "Раунд проигран."
        )
    },

    # series
    "series": {

        "series_score": (
            "\nТекущий счёт:"
            "\nПобеды - {wins}"
            "\nПоражения - {losses}"
        ),

        "series_win": (
            "\n{player_name}, ты победил серию! Спасибо за игру!"
        ),

        "series_lose": (
            "\n{player_name}, ты проиграл серию! Спасибо за игру!"
        ),

        "series_started": (
            "Серия началась!"
        ),

        "new_round": (
            "Новый раунд!"
        )
    },
    "series_results": {
        "series_win": (
            "Победа"
        ),

        "series_lose": (
            "Поражение"
        )
    },
    # stats
    "stats": {

        "stats_empty": (
            "\nУ игрока пока нет сыгранных серий."
        ),

        "stats_total_series": (
            "Всего серий"
        ),

        "stats_wins": (
            "Побед"
        ),

        "stats_losses": (
            "Поражений"
        ),

        "stats_winrate": (
            "Процент побед"
        ),

        "stats_text": (
            "\nВсего серий: {total_series}\n"
            "\nПобед: {wins}"
            "\nПоражений: {losses}"
            "\n--------------------------------"
            "\nПроцент побед: {winrate}%"
            "\n--------------------------------"
        )
    },

    # history
    "history": {

        "history_players": (
            "\nИстория игроков:"
        ),

        "player_history": (
            "\nИгрок: {player_name}"
        ),

        "series_history": (
            "\nСерия: {series_number}\n"
            "\nСложность: {level}"
            "\nРаундов: {rounds}"
            "\nПобед: {wins}"
            "\nПоражений: {losses}"
            "\n--------------------------------"
            "\nРезультат серии: {result}"
            "\n--------------------------------"
        ),

        "best_player": (
            "\nЛучший игрок: {player_name}"
            "\nПроцент побед: {winrate}%"
        )
    },

    # flow
    "flow": {

        "again_series": (
            "Сыграть еще одну серию? (Да/Нет): "
        ),

        "next_step": (
            "Добавить нового игрока? (Да/Нет): "
        )
    }
}
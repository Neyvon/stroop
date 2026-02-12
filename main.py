"""
Главный файл приложения "Экзаменационный Струп"
Тренировка избирательности внимания и помехоустойчивости
"""

from controllers.game_controller import GameController
from views.gui import StrupGameGUI


def main():
    """
    Точка входа в приложение
    """
    # Создаем контроллер игры
    game_controller = GameController()

    # Создаем графический интерфейс
    game_gui = StrupGameGUI(game_controller)

    # Запускаем приложение
    game_gui.run()


if __name__ == "__main__":
    main()
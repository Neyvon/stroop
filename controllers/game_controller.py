"""
Контроллер игры "Экзаменационный Струп"
"""

import random
from models.card import Card
from utils.constants import INITIAL_TIME, CARDS_PER_GAME, POINTS_CORRECT, POINTS_MISTAKE
from utils.constants import COLORS_FULL_NAMES


class GameController:
    """Контроллер, управляющий логикой игры"""

    def __init__(self):
        self.score = 0
        self.cards_processed = 0
        self.time_left = INITIAL_TIME
        self.current_card = None
        self.game_active = False
        self.cards_to_play = CARDS_PER_GAME

    def start_game(self):
        """Начинает новую игру"""
        self.score = 0
        self.cards_processed = 0
        self.time_left = INITIAL_TIME
        self.game_active = True
        self.generate_new_card()

    def generate_new_card(self):
        """Генерирует новую карточку"""
        self.current_card = Card()
        return self.current_card

    def process_answer(self, answer_key):
        """
        Обрабатывает ответ пользователя
        answer_key: ключ цвета (сокращенный) с кнопки
        Возвращает: (правильно_ли, сообщение, очки_за_ход)
        """
        if not self.game_active or not self.current_card:
            return False, "Игра не активна", 0

        is_correct = self.current_card.check_answer(answer_key)

        if is_correct:
            points = POINTS_CORRECT
            self.score += points
            message = f"+{points} очков!"
        else:
            points = POINTS_MISTAKE
            self.score += points
            correct_color = self.current_card.text_color_name
            message = f"Ошибка! Цвет: {correct_color} ({points} очков)"

        self.cards_processed += 1

        # Проверяем, не закончилась ли игра
        if self.cards_processed >= self.cards_to_play:
            self.game_active = False
            message += " | Игра завершена!"
        else:
            self.generate_new_card()

        return is_correct, message, points

    def update_time(self):
        """Обновляет время игры"""
        if self.game_active:
            self.time_left -= 1
            if self.time_left <= 0:
                self.game_active = False
                return True  # Время вышло
        return False  # Время еще есть

    def get_game_stats(self):
        """Возвращает статистику игры"""
        return {
            'score': self.score,
            'cards_processed': self.cards_processed,
            'time_left': self.time_left,
            'game_active': self.game_active
        }
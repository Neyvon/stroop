"""
Модель карточки для игры "Экзаменационный Струп"
"""

import random
from utils.constants import COLORS, COLORS_FULL_NAMES, EXAM_WORDS


class Card:
    """Класс, представляющий игровую карточку"""

    def __init__(self):
        self.word = random.choice(EXAM_WORDS)
        # Выбираем цвет для текста
        color_key = random.choice(list(COLORS.keys()))
        self.text_color_key = color_key
        self.text_color_name = COLORS_FULL_NAMES[color_key]  # Полное название цвета
        self.text_color_code = COLORS[color_key]

    def check_answer(self, user_answer):
        """
        Проверка ответа пользователя
        user_answer: ключ цвета (сокращенный), который нажал пользователь
        """
        # Получаем полное название цвета из сокращенного ключа
        user_color_full = COLORS_FULL_NAMES.get(user_answer, user_answer)
        # Сравниваем с полным названием цвета текста
        return user_color_full == self.text_color_name

    def get_display_text(self):
        """Возвращает текст для отображения"""
        return self.word

    def get_color_key(self):
        """Возвращает ключ цвета (для кнопок)"""
        return self.text_color_key

    def __str__(self):
        return f"Слово: {self.word}, Цвет: {self.text_color_name}"
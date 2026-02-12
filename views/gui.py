"""
Графический интерфейс для игры "Экзаменационный Струп"
"""

import tkinter as tk
from tkinter import messagebox
import random
from utils.constants import COLORS, COLORS_FULL_NAMES, EXAM_WORDS, WINDOW_WIDTH, WINDOW_HEIGHT


class StrupGameGUI:
    """Класс для управления графическим интерфейсом игры"""

    def __init__(self, controller):
        self.controller = controller
        self.root = tk.Tk()
        self.root.title("Экзаменационный Струп")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)

        self.button_words = {}  # Словарь для хранения текущих слов на кнопках
        self.setup_ui()
        self.setup_bindings()

    def setup_ui(self):
        """Настройка элементов интерфейса"""

        # Верхняя панель с информацией
        info_frame = tk.Frame(self.root, bg='#2c3e50', height=100)
        info_frame.pack(fill=tk.X, padx=10, pady=10)

        # Счет
        score_frame = tk.Frame(info_frame, bg='#2c3e50')
        score_frame.pack(side=tk.LEFT, padx=30, pady=10)

        tk.Label(
            score_frame,
            text="СЧЕТ",
            font=('Arial', 12, 'bold'),
            bg='#2c3e50',
            fg='white'
        ).pack()

        self.score_label = tk.Label(
            score_frame,
            text="0",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='#27ae60'
        )
        self.score_label.pack()

        # Время
        time_frame = tk.Frame(info_frame, bg='#2c3e50')
        time_frame.pack(side=tk.RIGHT, padx=30, pady=10)

        tk.Label(
            time_frame,
            text="ВРЕМЯ",
            font=('Arial', 12, 'bold'),
            bg='#2c3e50',
            fg='white'
        ).pack()

        self.time_label = tk.Label(
            time_frame,
            text="60",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='#e74c3c'
        )
        self.time_label.pack()

        # Прогресс
        progress_frame = tk.Frame(info_frame, bg='#2c3e50')
        progress_frame.pack(side=tk.TOP, pady=5)

        self.cards_label = tk.Label(
            progress_frame,
            text="Карточка: 0/20",
            font=('Arial', 14, 'bold'),
            bg='#2c3e50',
            fg='#3498db'
        )
        self.cards_label.pack()

        # Основная область с карточкой
        card_frame = tk.Frame(
            self.root,
            bg='white',
            relief=tk.RAISED,
            bd=3,
            highlightbackground='#bdc3c7',
            highlightthickness=1
        )
        card_frame.pack(expand=True, fill=tk.BOTH, padx=50, pady=30)

        self.card_label = tk.Label(
            card_frame,
            text="НАЖМИТЕ\n'НОВАЯ ИГРА'",
            font=('Arial', 36, 'bold'),
            bg='white',
            justify=tk.CENTER
        )
        self.card_label.pack(expand=True)

        # Панель с цветами-кнопками
        colors_frame = tk.Frame(self.root, bg='#ecf0f1', relief=tk.GROOVE, bd=2)
        colors_frame.pack(pady=20, padx=20, fill=tk.X)

        # Создаем две строки кнопок по 4 в каждой
        top_row = tk.Frame(colors_frame, bg='#ecf0f1')
        top_row.pack(pady=5)

        bottom_row = tk.Frame(colors_frame, bg='#ecf0f1')
        bottom_row.pack(pady=5)

        self.color_buttons = {}
        self.button_words = {}
        color_items = list(COLORS.items())

        # Первые 4 цвета в верхний ряд
        for i, (color_key, color_code) in enumerate(color_items[:4]):
            btn, word = self.create_confusing_button(top_row, color_key, color_code)
            btn.pack(side=tk.LEFT, padx=8)
            self.color_buttons[color_key] = btn
            self.button_words[color_key] = word

        # Остальные 4 цвета в нижний ряд
        for i, (color_key, color_code) in enumerate(color_items[4:]):
            btn, word = self.create_confusing_button(bottom_row, color_key, color_code)
            btn.pack(side=tk.LEFT, padx=8)
            self.color_buttons[color_key] = btn
            self.button_words[color_key] = word

        # Кнопка новой игры
        self.new_game_btn = tk.Button(
            self.root,
            text="НОВАЯ ИГРА",
            font=('Arial', 16, 'bold'),
            bg='#27ae60',
            fg='white',
            activebackground='#2ecc71',
            activeforeground='white',
            relief=tk.RAISED,
            bd=3,
            padx=30,
            pady=10,
            cursor='hand2',
            command=self.start_new_game
        )
        self.new_game_btn.pack(pady=20)

        # Область для сообщений
        self.message_label = tk.Label(
            self.root,
            text="Добро пожаловать в игру 'Экзаменационный Струп'!",
            font=('Arial', 12),
            fg='#34495e',
            bg='#f0f0f0',
            relief=tk.SUNKEN,
            bd=1,
            wraplength=700,
            pady=10
        )
        self.message_label.pack(pady=10, padx=20, fill=tk.X)

        # Отключаем кнопки цветов в начале
        self.disable_color_buttons()

    def create_confusing_button(self, parent, color_key, color_code):
        """
        Создает кнопку с запутывающим текстом
        На кнопке написано случайное экзаменационное слово,
        а не название цвета
        """
        # Выбираем случайное слово для кнопки (не связанное с цветом)
        random_word = random.choice(EXAM_WORDS)

        # Определяем цвет текста (для читаемости)
        dark_colors = ['СИНИЙ', 'ФИОЛЕТ.', 'КОР.']
        text_color = 'white' if color_key in dark_colors else 'black'

        btn = tk.Button(
            parent,
            text=random_word,  # Здесь теперь слово, а не название цвета!
            bg=color_code,
            fg=text_color,
            font=('Arial', 12, 'bold'),
            width=10,
            height=2,
            relief=tk.RAISED,
            bd=2,
            cursor='hand2',
            activebackground=color_code,
            activeforeground=text_color,
            command=lambda c=color_key: self.on_color_click(c)
        )

        return btn, random_word

    def shuffle_button_words(self):
        """Перемешивает слова на кнопках для дополнительной путаницы"""
        if not self.controller.game_active:
            return

        # Получаем все текущие слова с кнопок
        words = list(self.button_words.values())
        random.shuffle(words)

        # Присваиваем перемешанные слова кнопкам
        i = 0
        for color_key, btn in self.color_buttons.items():
            new_word = words[i]
            btn.config(text=new_word)
            self.button_words[color_key] = new_word
            i += 1

        # Запланировать следующее перемешивание через 10 секунд
        if self.controller.game_active:
            self.root.after(10000, self.shuffle_button_words)

    def setup_bindings(self):
        """Настройка привязок клавиш"""
        self.root.bind('<space>', lambda e: self.start_new_game())
        self.root.bind('<Escape>', lambda e: self.root.quit())

        # Привязка цифр к цветам
        self.root.bind('1', lambda e: self.on_color_click('КРАСНЫЙ'))
        self.root.bind('2', lambda e: self.on_color_click('ЗЕЛЕНЫЙ'))
        self.root.bind('3', lambda e: self.on_color_click('СИНИЙ'))
        self.root.bind('4', lambda e: self.on_color_click('ЖЕЛТЫЙ'))
        self.root.bind('5', lambda e: self.on_color_click('ФИОЛЕТ.'))
        self.root.bind('6', lambda e: self.on_color_click('ОРНЖ.'))
        self.root.bind('7', lambda e: self.on_color_click('РОЗОВЫЙ'))
        self.root.bind('8', lambda e: self.on_color_click('КОР.'))

    def start_new_game(self):
        """Начинает новую игру"""
        self.controller.start_game()
        self.update_display()
        self.enable_color_buttons()
        self.start_timer()

        # Первоначальное перемешивание слов на кнопках
        self.shuffle_button_words()

        self.message_label.config(
            text="Игра началась! Называйте ЦВЕТ слова, игнорируя текст на кнопках!",
            fg='#27ae60',
            font=('Arial', 12, 'bold')
        )

    def start_timer(self):
        """Запускает таймер игры"""
        def update_timer():
            if self.controller.game_active:
                time_out = self.controller.update_time()
                self.time_label.config(text=f"{self.controller.time_left}")

                if self.controller.time_left <= 10:
                    self.time_label.config(fg='#c0392b')  # Красный когда мало времени
                else:
                    self.time_label.config(fg='#e74c3c')

                if time_out:
                    self.message_label.config(
                        text="⏰ ВРЕМЯ ВЫШЛО! Игра завершена.",
                        fg='#c0392b'
                    )
                    self.disable_color_buttons()
                    self.card_label.config(text="ВРЕМЯ\nВЫШЛО!")
                    self.show_game_over()
                else:
                    self.root.after(1000, update_timer)

        self.root.after(1000, update_timer)

    def on_color_click(self, color_key):
        """Обработчик нажатия на кнопку цвета"""
        if not self.controller.game_active:
            return

        is_correct, message, points = self.controller.process_answer(color_key)
        self.update_display()

        # Показываем сообщение с анимацией
        if is_correct:
            self.message_label.config(text=f"✅ {message}", fg='#27ae60')
            self.flash_card('green')
        else:
            self.message_label.config(text=f"❌ {message}", fg='#c0392b')
            self.flash_card('red')

        # Каждые 3 правильных ответа перемешиваем слова на кнопках
        if is_correct and self.controller.cards_processed % 3 == 0:
            self.shuffle_button_words()
            self.message_label.config(
                text=self.message_label.cget("text") + " 🔄 Слова на кнопках перемешаны!",
                fg='#f39c12'
            )

        # Проверяем, не закончилась ли игра
        if not self.controller.game_active:
            self.disable_color_buttons()
            self.show_game_over()

    def flash_card(self, color):
        """Эффект мигания карточки"""
        original_bg = self.card_label.master['bg']
        self.card_label.master.config(bg=color)
        self.root.after(200, lambda: self.card_label.master.config(bg=original_bg))

    def update_display(self):
        """Обновляет отображение"""
        stats = self.controller.get_game_stats()

        # Обновляем метки
        self.score_label.config(text=f"{stats['score']}")
        self.cards_label.config(
            text=f"Карточка: {stats['cards_processed']}/{self.controller.cards_to_play}"
        )

        # Обновляем карточку
        if self.controller.current_card:
            card = self.controller.current_card
            self.card_label.config(
                text=card.get_display_text(),
                fg=card.text_color_code
            )

    def disable_color_buttons(self):
        """Отключает кнопки цветов"""
        for btn in self.color_buttons.values():
            btn.config(state=tk.DISABLED, relief=tk.SUNKEN)

    def enable_color_buttons(self):
        """Включает кнопки цветов"""
        for btn in self.color_buttons.values():
            btn.config(state=tk.NORMAL, relief=tk.RAISED)

    def show_game_over(self):
        """Показывает окно завершения игры"""
        stats = self.controller.get_game_stats()

        # Оценка результата
        if stats['score'] >= 150:
            grade = "🏆 ОТЛИЧНО! 🏆"
            comment = "Тебя не собьешь с толку!"
        elif stats['score'] >= 80:
            grade = "🌟 ХОРОШО! 🌟"
            comment = "Неплохая концентрация!"
        else:
            grade = "📚 НОРМАЛЬНО 📚"
            comment = "Попробуй еще раз!"

        messagebox.showinfo(
            "Игра завершена",
            f"{grade}\n\n"
            f"Ваш счет: {stats['score']}\n"
            f"Обработано карточек: {stats['cards_processed']}\n\n"
            f"{comment}\n"
            f"Продолжай тренировать внимание!"
        )

    def run(self):
        """Запускает главный цикл приложения"""
        self.root.mainloop()
import json
import re
import os

class PortfolioApp:
    def __init__(self, data_file="portfolio_data.json"):
        self.data_file = data_file
        self.blocks = self.load_data()

    def load_data(self):
        if not os.path.exists(self.data_file):
            print(f"Ошибка: Файл {self.data_file} не найден!")
            return {}
        with open(self.data_file, "r", encoding="utf-8") as file:
            return json.load(file)

    def draw_line(self, char="=", length=50):
        print(char * length)

    def display_menu(self):
        print("\n")
        self.draw_line("═")
        print("        ГЛАВНОЕ МЕНЮ ПОРТФОЛИО 'ОБО МНЕ'")
        self.draw_line("═")
        
        for key, item in self.blocks.items():
            print(f" [{key}] {item['title']}")
            
        self.draw_line("─")
        print(" [0] Выход из программы")
        self.draw_line("═")

    def show_block(self, block_id):
        block = self.blocks.get(block_id)
        if block:
            print("\n")
            self.draw_line("★", 40)
            print(f"РАЗДЕЛ: {block['title'].upper()}")
            self.draw_line("─", 40)
            print(block['text'])
            self.draw_line("★", 40)
            input("\nНажмите Enter, чтобы вернуться в меню...")
        else:
            print("\n[Ошибка] Раздел не найден.")
    def run(self):
        while True:
            self.display_menu()
            user_input = input("Выберите пункт меню: ").strip()

            if not re.match(r"^[0-8]$", user_input):
                print("\n[Ошибка] Некорректный ввод! Введите цифру от 0 до 8.")
                input("Нажмите Enter для продолжения...")
                continue

            if user_input == "0":
                print("\nСпасибо за просмотр портфолио! До встречи!")
                break

            self.show_block(user_input)

if __name__ == "__main__":
    app = PortfolioApp()
    app.display_menu()

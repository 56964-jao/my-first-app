import streamlit as st
import os
import random
import time

class MathDashGame:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        self.time_limit = 30  # เวลาในการเล่น (วินาที)
        self.difficulty_config = {
            "1": {"name": "Easy", "min": 1, "max": 10},
            "2": {"name": "Medium", "min": 10, "max": 99},
            "3": {"name": "Hard", "min": 100, "max": 999}
        }

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def select_difficulty(self):
        self.clear_screen()
        print("====================================")
        print("      ⚡ MATH DASH: SPEED ADDITION   ")
        print("====================================")
        print("Select Difficulty Level:")
        print("  [1] Easy   (Numbers 1 - 10)")
        print("  [2] Medium (Numbers 10 - 99)")
        print("  [3] Hard   (Numbers 100 - 999)")
        print("====================================")
        
        choice = input("Enter choice (1-3): ").strip()
        while choice not in self.difficulty_config:
            choice = input("Invalid! Enter 1, 2, or 3: ").strip()
        return self.difficulty_config[choice]

    def start_game(self):
        diff = self.select_difficulty()
        self.clear_screen()
        print(f"Mode: {diff['name']} | Time Limit: {self.time_limit} seconds")
        print("Get ready...")
        time.sleep(2)

        start_time = time.time()
        
        while True:
            elapsed_time = time.time() - start_time
            remaining_time = self.time_limit - elapsed_time

            if remaining_time <= 0:
                print("\n⏰ TIME'S UP!")
                break

            num1 = random.randint(diff["min"], diff["max"])
            num2 = random.randint(diff["min"], diff["max"])
            correct_answer = num1 + num2

            print(f"\n[Time Left: {int(remaining_time)}s] Score: {self.score}")
            try:
                user_input = input(f"👉 {num1} + {num2} = ").strip()
                
                # เช็กเวลาอีกรอบหลังผู้ใช้นานเกินไปในการพิมพ์
                if time.time() - start_time >= self.time_limit:
                    print("\n⏰ Time ran out before you submitted!")
                    break

                if int(user_input) == correct_answer:
                    print("✅ Correct!")
                    self.score += 1
                else:
                    print(f"❌ Wrong! (Correct answer was {correct_answer})")
                
                self.total_questions += 1

            except ValueError:
                print("⚠️ Invalid input! Skipped.")

        self.show_results(diff['name'])

    def show_results(self, difficulty_name):
        time.sleep(1.5)
        self.clear_screen()
        print("====================================")
        print("             GAME OVER              ")
        print("====================================")
        print(f"Difficulty  : {difficulty_name}")
        print(f"Final Score : {self.score}")
        print(f"Total Attempted : {self.total_questions}")
        if self.total_questions > 0:
            accuracy = (self.score / self.total_questions) * 100
            print(f"Accuracy    : {accuracy:.1f}%")
        print("====================================")

if __name__ == "__main__":
    game = MathDashGame()
    game.start_game()

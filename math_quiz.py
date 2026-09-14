import streamlit as stฃ
import random
import time

def generate_question():
    num1 = random.randint(1, 12)
    num2 = random.randint(1, 12)
    operator = random.choice(['+', '-', '*'])
    
    if operator == '+':
        answer = num1 + num2
    elif operator == '-':
        # ป้องกันไม่ให้คำตอบติดลบ
        if num1 < num2:
            num1, num2 = num2, num1
        answer = num1 - num2
    else:
        answer = num1 * num2
        
    return f"{num1} {operator} {num2}", answer

def start_quiz():
    score = 0
    total_questions = 5
    print("=== ยินดีต้อนรับสู่เกมคณิตศาสตร์คิดเร็ว! ===")
    print(f"คุณต้องตอบคำถามทั้งหมด {total_questions} ข้อ\n")
    
    start_time = time.time()
    
    for i in range(1, total_questions + 1):
        question, correct_answer = generate_question()
        try:
            user_answer = int(input(f"ข้อที่ {i}: {question} = "))
            if user_answer == correct_answer:
                print("✓ ถูกต้อง!")
                score += 1
            else:
                print(f"✗ ผิด! คำตอบที่ถูกต้องคือ {correct_answer}")
        except ValueError:
            print("✗ กรุณากรอกเฉพาะตัวเลขเท่านั้น")
        print("-" * 20)
        
    end_time = time.time()
    elapsed_time = round(end_time - start_time, 2)
    
    print("\n=== สรุปผลการเล่น ===")
    print(f"คะแนนของคุณ: {score}/{total_questions}")
    print(f"ใช้เวลาทั้งหมด: {elapsed_time} วินาที")

if __name__ == "__main__":
    start_quiz()

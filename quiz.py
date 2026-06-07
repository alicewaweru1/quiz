import json
import random
import time

QUESTION_FILE = "questions.json"


def load_questions(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data.get("questions", [])
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: questions.json contains invalid JSON.")
        return []


def ask_question(question_data):
    print(f"\n{question_data['text']}")
    for label, answer in question_data["choices"].items():
        print(f"  {label}. {answer}")

    while True:
        try:
            user_input = input("Your answer (A, B, C, D): ").strip().upper()
            if user_input not in question_data["choices"]:
                raise ValueError("Please choose A, B, C, or D.")
            return user_input == question_data["correct"]
        except ValueError as exc:
            print(f"Invalid input: {exc}")


def get_feedback(score, total):
    if score == total:
        return "Excellent! Perfect score!"
    if score >= total * 0.75:
        return "Good job! You know your stuff."
    if score >= total * 0.5:
        return "Nice effort. A little more practice and you'll do even better."
    return "Try again. Review the questions and keep practicing."


def choose_category(questions):
    categories = sorted({q["category"] for q in questions})
    if len(categories) <= 1:
        return categories[0] if categories else None

    print("Choose a category:")
    for index, category in enumerate(categories, start=1):
        print(f"  {index}. {category}")

    while True:
        try:
            choice = input("Enter a category number: ").strip()
            if not choice.isdigit():
                raise ValueError("Enter the number of your chosen category.")
            choice_index = int(choice) - 1
            if choice_index < 0 or choice_index >= len(categories):
                raise IndexError("Category number is out of range.")
            return categories[choice_index]
        except (ValueError, IndexError) as exc:
            print(f"Invalid selection: {exc}")


def main():
    questions = load_questions(QUESTION_FILE)
    if not questions:
        print("No questions found. Please add questions to questions.json.")
        return

    category = choose_category(questions)
    if category:
        questions = [q for q in questions if q["category"] == category]

    random.shuffle(questions)

    print("\nWelcome to the CLI Quiz Game!")
    print("Answer the questions and see your score at the end.")

    score = 0
    for index, question in enumerate(questions, start=1):
        print(f"\nQuestion {index} of {len(questions)}")
        if ask_question(question):
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. The correct answer was {question['correct']}.\n")
        time.sleep(0.5)

    print("\nQuiz complete!")
    print(f"Your score: {score} out of {len(questions)}")
    print(get_feedback(score, len(questions)))

 
if __name__ == "__main__":
    main()

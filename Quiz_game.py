import random


import utils.transport
import utils.session
def load_questions(path):
    """Reads questions from a pipe-delimited file and returns a list of dicts."""
    questions = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or "|" not in line:
                continue
            question_text, answer_text = line.split("|", 1)
            questions.append({
                "question": question_text.strip(),
                "answer": answer_text.strip()
            })
    return questions

def ask_question(q):
    """Prints a question, checks the user's answer, and returns True or False."""
    print(f"\nQuestion: {q['question']}")
    user_answer = input("Your answer: ")
    return user_answer.strip().lower() == q["answer"].strip().lower()


def get_question_count(max_questions):
    """Prompts the user for how many questions they want to answer."""
    while True:
        choice = input(f"\nHow many questions would you like to answer? (1-{max_questions}): ").strip()
        if choice.isdigit():
            count = int(choice)
            if 1 <= count <= max_questions:
                return count
        print(f"Please enter a valid number between 1 and {max_questions}.")


def play_quiz(all_questions):
    """Runs a single round of the quiz and displays results."""
    quiz_pool = all_questions.copy()
    random.shuffle(quiz_pool)

    num_questions = get_question_count(len(quiz_pool))
    selected_questions = quiz_pool[:num_questions]

    score = 0
    missed_questions = []

    for index, q in enumerate(selected_questions, start=1):
        print(f"\n--- [{index}/{num_questions}] ---")
        if ask_question(q):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}")
            missed_questions.append(q)

    percentage = (score / num_questions) * 100
    print("\n==============================")
    print(f"Final Score: {score}/{num_questions} ({percentage:.1f}%)")
    print("==============================")

    if missed_questions:
        print("\nQuestions to review:")
        for item in missed_questions:
            print(f"- {item['question']} -> Answer: {item['answer']}")
    else:
        print("\nPerfect score! You got every question right.")


def main():
    file_path = "questions.txt"
    try:
        questions = load_questions(file_path)
    except FileNotFoundError:
        print(f"Error: '{file_path}' was not found. Make sure it is in the same folder.")
        return

    if not questions:
        print(f"Error: '{file_path}' is empty or improperly formatted.")
        return

    print("Welcome to the Python Quiz Game!")

    while True:
        play_quiz(questions)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
if __name__ == "__main__":

    main()
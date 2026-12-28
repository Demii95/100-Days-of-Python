from question_model import Question
from data import question_data
from quiz_brain import QuizBrain


question_bank=[]
for item in question_data:
    question_text=item["text"]
    question_answer=item["answer"]
    question=Question(question_text, question_answer)
    question_bank.append(question)

quiz_brain=QuizBrain(question_bank)

while quiz_brain.still_has_questions():
    quiz_brain.next_question()
print("You've completed the quiz")
print(f"Your final score is {quiz_brain.score}/{len(quiz_brain.questions_list)}")
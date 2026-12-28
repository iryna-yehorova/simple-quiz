from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
for item in question_data:
    question_bank.append(Question(**item))

quiz = QuizBrain(question_bank)

is_quiz_active = True

while is_quiz_active and quiz.still_has_questions():
   current_question, user_answer = quiz.next_question()
   if quiz.check_answer(user_answer):
       print(f"Your score is {quiz.score}")
   else:
       print(f"The correct answer was {current_question.answer}")
       is_quiz_active = False
print('---')

print(f"You've completed the quiz!")
print(f"Your final score is {quiz.score}")
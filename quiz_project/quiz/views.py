from django.shortcuts import render
from .models import Question, UserAnswer


def home(request):

    if request.method == "POST":

        score = 0

        questions = Question.objects.all()

        for q in questions:

            selected = request.POST.get(str(q.id))

            if selected:

                UserAnswer.objects.create(
                    question=q,
                    selected_answer=selected
                )

                if selected == q.answer:
                    score += 1

        return render(
            request,
            'result.html',
            {
                'score': score,
                'total': questions.count()
            }
        )

    questions = Question.objects.all()

    return render(
        request,
        'home.html',
        {
            'questions': questions
        }
    )








from django.views import View
from django.shortcuts import render, redirect, get_object_or_404

from ResourceFinder.forms.questionForm import QuestionModelForm
from ResourceFinder.models.question import Question


class QuestionView(View):
    template_name = "questions_all.html"

    def get(self, request, pk=None):
        if pk is not None:
            return self.get_single_question(request, pk)
        else:
            return self.get_all_questions(request)

    def get_all_questions(self, request):
        questions = Question.objects.filter(isActive=True)
        return render(request, "questions_all.html", {"questions": questions})

    def get_single_question(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        form = QuestionModelForm()
        return render(request, self.template_name, {"question": question, "form": form})

    def post(self, request):
        question = QuestionModelForm(request.POST)
        if question.is_valid():
            question.save()
            return redirect('questions_all')
        return render(request, self.template_name, {'question_form': question})

class QuestionCreateView(View):
    template_name = "questions_create.html"

    def get(self, request):
        question = QuestionModelForm()
        return render(request, self.template_name, {"question_form": question})

    def post(self, request):
        question = QuestionModelForm(request.POST)
        if question.is_valid():
            question.save()
            return redirect("questions_all")
        else:
            return render(request, self.template_name, {"question_form": question})


class QuestionUpdateView(View):
    template_name = "questions_edit.html"

    def get(self, request, pk):
        question_model = get_object_or_404(Question, pk=pk)
        question = QuestionModelForm(instance=question_model)
        return render(request, self.template_name, {"question_form": question})

    def post(self, request, pk):
        question_model = get_object_or_404(Question, pk=pk)
        question = QuestionModelForm(
            request.POST, request.FILES, instance=question_model
        )

        if question.is_valid():
            question.save()
            return redirect("questions_all")
        else:
            return render(request, self.template_name, {"question_form": question})


class QuestionDeleteView(View):
    template_name = "questions_delete.html"

    def get(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        return render(request, self.template_name, {"question_form": question})

    def post(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        question.delete()
        return redirect("questions_all")

import json

from django.http import JsonResponse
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
            return redirect("questions_all")
        return render(request, self.template_name, {"form": question})


class QuestionCreateView(View):
    template_name = "questions_create.html"

    def get(self, request):
        question = QuestionModelForm()
        return render(request, self.template_name, {"form": question})

    def post(self, request):
        form = QuestionModelForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect("questions_all")


class QuestionEditView(View):
    template_name = "questions_edit.html"

    def get(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        # Ensure the data is JSON serialized for the form
        form = QuestionModelForm(initial={
            "questionText": question.questionText,
            "replies": ", ".join(question.replies),  # Convert list to comma-separated string
            "resourceAnswers": ", ".join(
                [f"{item['reply']}: {item['bool']}" for item in question.resourceAnswers]
            ),
            "questionType": question.questionType,
            "isActive": question.isActive,
        })
        return render(request, self.template_name, {"form": form, "question": question})

    def post(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        form = QuestionModelForm(request.POST, instance=question)
        if form.is_valid():
            question.resourceAnswers = form.cleaned_data["resourceAnswers"]
            question.save()

        return redirect("questions_all")

class QuestionDeleteView(View):
    template_name = "questions_delete.html"

    def get(self, request, pk):
        question_model = get_object_or_404(Question, pk=pk)
        return render(request, self.template_name, {"question": question_model})

    def post(self, request, pk):
        question_model = get_object_or_404(Question, pk=pk)
        question_model.delete()
        return redirect("questions_all")

from django.views import View
from django.views.generic.edit import DeleteView
from django.urls import reverse, reverse_lazy
from django.shortcuts import render, get_object_or_404, redirect
from ResourceFinder.forms.surveyEditForm import SurveyEditForm
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.forms.surveyForm import SurveyForm, SurveyCreationForm


# pragma: no cover
def get_resources_from_answers(user_answers):
    question_ids_with_exact_match = set()

    for field_name, answer in user_answers.items():
        question_id = int(field_name.split("_")[1])
        question = Question.objects.get(pk=question_id)

        if answer in question.resourceAnswers:
            question_ids_with_exact_match.add(question_id)

    resource_ids = set()
    for question_id in question_ids_with_exact_match:
        survey_questions = SurveyQuestion.objects.filter(questionID_id=question_id)
        for sq in survey_questions:
            if sq.surveyID.resourceName:
                resource_ids.add(sq.surveyID.resourceName.pk)

    resources = Resource.objects.filter(pk__in=resource_ids)
    return resources


class SurveyView(View):
    template_name = "surveys.html"

    def get(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyForm(survey=survey)
        return render(request, self.template_name, {"survey": survey, "form": form})

    def post(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyForm(survey=survey, data=request.POST)
        if form.is_valid():
            user_answers = form.cleaned_data
            resources = get_resources_from_answers(user_answers)
            return render(
                request,
                self.template_name,
                {
                    "survey": survey,
                    "form": form,
                    "resources": resources,
                },
            )
        else:
            return render(request, self.template_name, {"survey": survey, "form": form})


class SurveyCreateView(View):
    template_name = "surveys_create.html"

    def get(self, request):
        survey = SurveyCreationForm()
        return render(request, self.template_name, {"form": survey})

    def post(self, request):
        survey = SurveyCreationForm(request.POST)

        if survey.is_valid():
            survey = survey.save()
            return redirect("survey_detail", survey.pk)
        else:
            return render(request, self.template_name, {"form": survey})


class SurveyDeleteView(DeleteView):
    model = Survey
    template_name = 'surveys_delete.html'
    context_object_name = 'survey'
    success_url = reverse_lazy('surveys_all')


class SurveyEditView(View):
    template_name = "surveys_edit.html"
    context_object_name = "survey"

    def get(self, request):
        survey = SurveyEditForm()
        return render(request, self.template_name, {"form": survey})

    def post(self, request):
        survey = Survey.objects.get(pk=request.POST.get("surveyID"))
        if survey.is_valid():
            survey.save()
            return redirect(reverse("surveys_all"))
        return render(request, self.template_name, {"form": survey})


class AllSurveysView(View):
    template_name = "surveys_all.html"

    def get(self, request):
        surveys = Survey.objects.filter(isActive=True)
        return render(request, self.template_name, {"surveys": surveys})

    def post(self, request):
        survey = SurveyCreationForm(request.POST)
        if survey.is_valid():
            survey.save()
            return redirect("surveys_all")
        return render(request, self.template_name, {"form": survey})

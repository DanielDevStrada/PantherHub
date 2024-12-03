import json
from django.views import View
from django.urls import reverse
from django.shortcuts import render, get_object_or_404, redirect
from ResourceFinder.forms.surveyEditForm import SurveyEditForm
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.forms.surveyForm import SurveyForm, SurveyCreationForm


# pragma: no cover
def get_resources_from_answers(user_answers):
    matching_question_ids = set()
    for field_name, answer in user_answers.items():
        question_id = int(field_name.split("_")[1])
        question = Question.objects.get(pk=question_id)

        if isinstance(question.resourceAnswers, str):
            resource_answers = json.loads(question.resourceAnswers)
        else:
            resource_answers = question.resourceAnswers

        for resource_answer in resource_answers:
            if resource_answer["reply"] == answer and resource_answer["bool"]:
                matching_question_ids.add(question_id)

    active_survey_questions = SurveyQuestion.objects.filter(
        questionID_id__in=matching_question_ids, isActive=True
    )

    # Collect unique resource IDs from active surveys
    resource_ids = {
        sq.surveyID.resourceName.pk
        for sq in active_survey_questions
        if sq.surveyID.isActive and sq.surveyID.resourceName
    }

    # Retrieve and return the matching resources
    resources = Resource.objects.filter(pk__in=resource_ids).distinct()
    return resources


class SurveyView(View):
    template_name = "surveys.html"

    def get(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        survey_questions = SurveyQuestion.objects.filter(surveyID=survey.surveyID)
        resource_answers = []
        for survey_question in survey_questions:
            question = survey_question.questionID  # Access the associated Question
            if question.resourceAnswers:
                resource_answers.append({
                    'questionText': question.questionText,
                    'resourceAnswers': question.resourceAnswers
                })
        form = SurveyForm(survey=survey)

        context = {
            'survey': survey,
            'resource_answers': resource_answers,
            'form': form
        }
        return render(request, self.template_name, context)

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
        form = SurveyCreationForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = SurveyCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("surveys_all")
        return render(request, self.template_name, {"form": form})


class SurveyDeleteView(View):
    template_name = "surveys_delete.html"

    def get(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        return render(request, self.template_name, {"survey": survey})

    def post(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        survey.delete()
        return redirect("surveys_all")


class SurveyEditView(View):
    template_name = "surveys_edit.html"

    def get(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyEditForm(instance=survey)
        return render(request, self.template_name, {"form": form, "survey": survey})

    def post(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyEditForm(request.POST, instance=survey)
        print(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return redirect(reverse("surveys_all"))

        return render(request, self.template_name, {"form": form, "survey": survey})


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

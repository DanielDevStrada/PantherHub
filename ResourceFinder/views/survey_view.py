import json

from django.db import transaction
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
    template_name = "surveys_delete.html"
    context_object_name = "survey"
    success_url = reverse_lazy("surveys_all")


class SurveyEditView(View):
    template_name = "surveys_edit.html"

    def get(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyEditForm(instance=survey)
        return render(request, self.template_name, {"form": form, "survey": survey})

    def post(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyEditForm(request.POST, instance=survey)
        if form.is_valid():
            with transaction.atomic():
                # Save the survey first (this is where you update the survey itself)
                survey = form.save()

                # Now handle the intermediate SurveyQuestion entities
                current_question_ids = [int(q_id) for q_id in request.POST.getlist(
                    'questions')]  # assuming 'questions' is a list of question IDs
                existing_question_ids = set(
                    survey.questions.values_list('id', flat=True))  # existing question IDs linked to this survey

                # Find which questions to add (those that are selected but not currently linked)
                new_question_ids = set(current_question_ids) - existing_question_ids
                for new_question_id in new_question_ids:
                    question = Question.objects.get(id=new_question_id)
                    SurveyQuestion.objects.create(survey=survey, question=question)

                # Find which questions to remove (those that are no longer selected)
                questions_to_remove = existing_question_ids - set(current_question_ids)
                for remove_question_id in questions_to_remove:
                    SurveyQuestion.objects.filter(survey=survey, question_id=remove_question_id).delete()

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

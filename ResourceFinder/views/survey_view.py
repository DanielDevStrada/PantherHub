from django.views import View
from django.shortcuts import render, get_object_or_404
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.forms.surveyForm import SurveyForm

#pragma: no cover
class SurveyView(View):
    template_name = 'surveys.html'

    def get(self, request, pk=None):
        if pk is not None:
            return self.get_single_survey(request, pk)
        else:
            return self.get_all_surveys(request)

    def get_all_surveys(self, request):
        surveys = Survey.objects.filter(isActive=True)
        return render(request, 'surveys_all.html', {'surveys': surveys})

    def get_single_survey(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyForm(survey=survey)
        return render(request, self.template_name, {'survey': survey, 'form': form})

    def post(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        form = SurveyForm(survey=survey, data=request.POST)
        if form.is_valid():
            user_answers = form.cleaned_data
            resources = self.get_resources_from_answers(user_answers)
            return render(request, self.template_name, {
                'survey': survey,
                'form': form,
                'resources': resources,
            })
        else:
            return render(request, self.template_name, {'survey': survey, 'form': form})

    def get_resources_from_answers(self, user_answers):
        question_ids_with_exact_match = set()

        for field_name, answer in user_answers.items():
            question_id = int(field_name.split('_')[1])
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

class AllSurveys(View):
    template_name = 'surveys_all.html'

    def get(self, request):
        surveys = Survey.objects.filter(isActive=True)
        return render(request, self.template_name, {'surveys': surveys})

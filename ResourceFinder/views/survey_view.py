from django.views import View
from django.shortcuts import render, get_object_or_404
from ResourceFinder.models.resource import Survey


#pragma: no cover
class SurveyView(View):
    template_name = 'surveys.html'

    def get(self, request, pk=None):
        if pk is not None:
            return self.get_single_survey(request, pk)
        else:
            return self.get_all_surveys(request)

    def get_all_surveys(self, request):
        surveys = Survey.objects.all()
        return render(request, self.template_name, {'surveys': surveys})

    def get_single_survey(self, request, pk):
        survey = get_object_or_404(Survey, pk=pk)
        return render(request, self.template_name, {'survey': survey})

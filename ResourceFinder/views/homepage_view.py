from django.views import View
from django.shortcuts import render


from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.department import Department

#pragma: no cover
class HomePageView(View):
    template_name = 'homepage.html'

    def get(self, request):
        context = {
            'recent_surveys': self.get_recent_surveys(),
            'suggested_resources': self.get_suggested_resources(),
            'news_updates': self.get_news_updates(),
            'departments': self.get_departments()
        }
        return render(request, self.template_name, context)

    def get_recent_surveys(self):
        return Survey.objects.filter(isActive=True).order_by('-createdOn')[:5]

    def get_suggested_resources(self):
        return Resource.objects.all().order_by('?')[:5]

    def get_news_updates(self):
        return ["Campus expansion plans revealed", "New health services available"]

    def get_departments(self):
        return Department.objects.prefetch_related('resource_set').all()

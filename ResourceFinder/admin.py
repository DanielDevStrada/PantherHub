from django.contrib import admin
from .models.resource import Resource
from .models.survey import Survey
from .models.department import Department
from .models.departmentHoursOfOperation import DepartmentHoursOfOperation
from .models.question import Question
from .models.surveyQuestion import SurveyQuestion

admin.site.register(Survey)
admin.site.register(Resource)
admin.site.register(Department)
admin.site.register(DepartmentHoursOfOperation)
admin.site.register(Question)
admin.site.register(SurveyQuestion)

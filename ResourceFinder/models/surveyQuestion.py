from django.db import models


from .base import BaseModel

class SurveyQuestion(BaseModel):
    surveyQuestionID = models.AutoField(primary_key=True)
    surveyID = models.ForeignKey("ResourceFinder.survey", on_delete=models.CASCADE)
    questionID = models.ForeignKey("ResourceFinder.question", on_delete=models.CASCADE)
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.surveyQuestionID}"

    class Meta:
        unique_together = ("surveyID", "questionID")




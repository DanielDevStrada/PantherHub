from django.db import models
from .base import BaseModel


class Question(BaseModel):
    class QuestionTypes(models.IntegerChoices):
        MULTIPLE_CHOICE = 1, 'Multiple Choice'
        YES_NO = 2, 'Yes/No'

    questionID = models.AutoField(primary_key=True)
    questionText = models.CharField(max_length=255)
    replies = models.JSONField()
    questionType = models.PositiveSmallIntegerField(
        choices=QuestionTypes.choices,
        default=QuestionTypes.MULTIPLE_CHOICE
    )
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.questionText

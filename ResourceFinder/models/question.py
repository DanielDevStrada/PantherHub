from django.db import models
from .base import BaseModel


class Question(BaseModel):
    questionID = models.AutoField(primary_key=True)
    questionText = models.CharField(max_length=255, unique=True)
    replies = models.JSONField(default=list)
    resourceAnswers = models.JSONField(default=list)
    questionType = models.CharField(max_length=255)
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.questionText

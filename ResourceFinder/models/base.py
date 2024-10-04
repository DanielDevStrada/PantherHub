from abc import abstractmethod, ABCMeta

from django.db import models


class BaseModelMeta(ABCMeta, type(models.Model)):
    pass


class BaseModel(models.Model, metaclass=BaseModelMeta):
    createdOn = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True

    @abstractmethod
    def __str__(self):
        pass

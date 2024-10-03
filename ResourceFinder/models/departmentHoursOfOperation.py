from django.db import models

from ..models.base import BaseModel
from ..models.department import Department


class DepartmentHoursOfOperation(BaseModel):
    departmentHoursOfOperationID = models.AutoField(primary_key=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    dayOfWeek = models.CharField(max_length=3)
    openTime = models.TimeField()
    closeTime = models.TimeField()

    def __str__(self):
        return f"DepartmentHoursOfOperation: {self.dayOfWeek} -  {self.openTime} to {self.closeTime}"

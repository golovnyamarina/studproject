from django.db import models


class Students(models.Model):
    surname = models.CharField(max_length=60)
    name = models.CharField(max_length=40)
    patronymic = models.CharField(max_length=60)
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateTimeField()
    group = models.CharField(max_length=10)
    autobiography = models.CharField(max_length=400)
    photography = models.ImageField(upload_to="images/")


class Sessions(models.Model):
    student_id = models.OneToOneField(Students, on_delete=models.CASCADE)
    grade1 = models.IntegerField()
    grade2 = models.IntegerField()
    grade3 = models.IntegerField()
    grade4 = models.IntegerField()
    result = models.FloatField()

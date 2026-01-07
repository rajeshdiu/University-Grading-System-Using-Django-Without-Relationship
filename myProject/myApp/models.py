from django.db import models

class SGPARecord(models.Model):
    student_name = models.CharField(max_length=100,null=True)
    department = models.CharField(max_length=100,null=True)
    roll_no = models.CharField(max_length=20,null=True)
    semester = models.CharField(max_length=10,null=True)

    subject = models.CharField(max_length=100,null=True)
    marks = models.IntegerField(null=True)
    credit = models.FloatField(null=True)
    grade = models.CharField(max_length=2,null=True)
    grade_point = models.FloatField(null=True)
    credit_grade_point = models.FloatField(null=True)
    Student_Image=models.ImageField(null=True,upload_to="Image")

    def __str__(self):
        return self.student_name

from django.db import models

# Create your models here.

# models → Django-র models module
# Model → Django-র একটা base (parent) class
# models.Model হলো Django-র Model class, যেটা ইনহেরিট করলে তোমার ক্লাসটা ডাটাবেস টেবিলে পরিণত হয়।
# models.CASCADE মানে: যাকে reference করা হয়েছে সে delete হলে, এই record-ও delete হবে।

class Student(models.Model):
    name = models.CharField(max_length=200)
    roll = models.CharField(max_length=50, unique=True)
    class_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.roll})"
     
    
class Subject(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name


class Result(models.Model):
    student = models.ForeignKey(Student, related_name='results', on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, related_name='results', on_delete=models.CASCADE)
    marks = models.PositiveIntegerField()  # 0-100 expected

    class Meta:
        unique_together = ('student', 'subject')  # one result per student-subject

    def __str__(self):
        return f"{self.student.roll} - {self.subject.name}: {self.marks}"
    
    
    
    
#     Meta হলো Django Model-এর inner configuration class
# মানে — model-এর behavior / rule / settings এখানে define করা হয়।

# এটা database table-এর জন্য extra rules বলে দেয়।
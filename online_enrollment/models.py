from django.db import models

# Create your models here.
class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name + " " + self.last_name}"
    
class Course(models.Model):
    Course_ID = models.CharField(max_length=50)
    Course_Name = models.CharField(max_length=100)
    Description = models.CharField(max_length=1000)
    Duration = models.CharField(max_length=100)
    Tuition_Fee = models.IntegerField()

    def __str__(self):
        return f"{self.Course_ID}"

class Enrollment(models.Model):
    Enrollment_ID = models.CharField(max_length=50)
    Student_ID = models.CharField(max_length=50)
    Course_ID = models.CharField(max_length=50)
    Enrollment_Date = models.DateField()
    Status = models.CharField(max_length=50,null=True)

    def __str__(self):
        return f"{self.Enrollment_ID}"
    
class Payment(models.Model):
    Payment_ID = models.CharField(max_length=50)
    Enrollment_ID = models.CharField(max_length=50)
    Payment_Method = models.CharField(max_length=50)
    Amount = models.IntegerField(null=True)
    Status = models.CharField(max_length=50,null=True)
    

    def __str__(self):
        return f"{self.Payment_ID}"
    
class Schedule(models.Model):
    Schedule_ID = models.CharField(max_length=50)
    Course_ID = models.CharField(max_length=50)
    Start_Date = models.DateField()
    End_Date = models.DateField()
    Time_Slots = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.Schedule_ID}"
    
class Invoice(models.Model):
    Invoice_ID = models.CharField(max_length=50)
    Enrollment_ID = models.CharField(max_length=50)
    Invoice_Date = models.DateField()
    Due_Date = models.DateField()
    Total_Amount = models.IntegerField()
    
    def __str__(self):
        return f"{self.Invoice_ID}"










    


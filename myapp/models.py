from django.contrib.auth.models import User
from django.db import models
from django.db.models import Model


class department(models.Model):
    name=models.CharField(max_length=100)

class course(models.Model):
    name = models.CharField(max_length=100)
    DEPARTMENT=models.ForeignKey(department,on_delete=models.CASCADE)
    duration=models.CharField(max_length=100)
    description=models.CharField(max_length=100)

class course_fee(models.Model):
    COURSE = models.ForeignKey(course, on_delete=models.CASCADE)
    amount = models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    due_date = models.CharField(max_length=100)
    semester=models.CharField(max_length=200)

class bus(models.Model):
    status=models.CharField(max_length=100)
    bus_number = models.CharField(max_length=100)
    capacity = models.CharField(max_length=100)
    driver_name = models.CharField(max_length=100)
    contact_no = models.CharField(max_length=100)
    latitude=models.CharField(max_length=200,null=True)
    longitude=models.CharField(max_length=200,null=True)

    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE,default=1)




class bus_route(models.Model):
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    fee = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    BUS = models.ForeignKey(bus,on_delete=models.CASCADE,default=1)

class student(models.Model):
    name = models.CharField(max_length=100)
    admission_no = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    semester = models.CharField(max_length=100)
    COURSE = models.ForeignKey(course,on_delete=models.CASCADE)
    BUS = models.ForeignKey(bus,on_delete=models.CASCADE)
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE,default=1)

class parent(models.Model):
    name = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    STUDENT= models.ForeignKey(student, on_delete=models.CASCADE)

class bus_pass(models.Model):
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    BUS = models.ForeignKey(bus, on_delete=models.CASCADE)
    BUS_ROUTE = models.ForeignKey(bus_route, on_delete=models.CASCADE)
    issue_date = models.DateField()
    expiry_date = models.DateField()
    status = models.CharField(max_length=100)

class attendence(models.Model):
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    date = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

class fine(models.Model):
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    reason = models.CharField(max_length=100)
    amount = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

class bus_payment(models.Model):
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    type = models.CharField(max_length=100)
    amount = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    status = models.CharField(max_length=100)


class notification(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    date = models.CharField(max_length=100)

class complaint(models.Model):
    description = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    reply = models.CharField(max_length=100)
    reply_date = models.CharField(max_length=100)

class notification_college_fee(models.Model):
    COURSE = models.ForeignKey(course, on_delete=models.CASCADE)
    COURSE_FEE =models.ForeignKey(course_fee, on_delete=models.CASCADE)
    from_date = models.DateField()
    to_date = models.DateField()
    due_date = models.DateField()
    fine = models.CharField(max_length=100)
    fine_due_date= models.CharField(max_length=100)
    amount=models.CharField(max_length=200)



class notification_college_bus_fee(models.Model):
    BUS = models.ForeignKey(bus, on_delete=models.CASCADE)
    from_date = models.DateField()
    to_date = models.DateField()
    due_date = models.DateField()
    fine = models.CharField(max_length=100)
    fine_due_date= models.CharField(max_length=10000)
    amount=models.CharField(max_length=100)


class college_payment(models.Model):
    STUDENT = models.ForeignKey(student, on_delete=models.CASCADE)
    type = models.CharField(max_length=100)
    amount = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=100)
    notification_college_fee = models.ForeignKey(notification_college_fee,on_delete=models.CASCADE,null=True)

class digital_notice_board(models.Model):
    title=models.CharField(max_length=100)
    content=models.CharField(max_length=100)
    date=models.CharField(max_length=100)

class chat(models.Model):
    message=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    USER = models.ForeignKey(student, on_delete=models.CASCADE)
    # LOGIN = models.ForeignKey(User,on_delete=models.CASCADE,default=1)



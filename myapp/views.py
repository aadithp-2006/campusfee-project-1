import datetime
import random
import smtplib

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User, Group
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache

from .models import *
# from myapp.models import department, course, course_fee, bus, bus_route, student, parent, notification_college_fee, \
#     notification_college_bus_fee, college_payment, complaint, bus_payment, digital_notice_board, notification

print(make_password("12345678"))

def loginn(request):
    return render(request,'login.html')

def login_home(request):
    username=request.POST['textfield2']
    password=request.POST['textfield3']
    data=authenticate(request,username=username,password=password)
    if data is not None:
        login(request,data)
        if data.is_superuser:
            return HttpResponse("<script>alert('welcome admin');window.location='/admin_home' </script>")
    else:
        return HttpResponse("<script>alert('invalid');window.location='/' </script>")

@login_required(login_url='/')
@never_cache
def change_password_admin(request):
    return render(request, 'admin/change_password_admin.html')
@login_required(login_url='/')
@never_cache
def change_password_admin_post(request):
    old_password = request.POST['textfield']
    new_password = request.POST['textfield2']
    confirm_password = request.POST['textfield3']
    data = check_password(old_password,request.user.password)
    if data:
        if new_password == confirm_password:
            obj = request.user
            obj.set_password(new_password)
            obj.save()
            return HttpResponse("<script>alert('Updated');window.location='/' </script>")
        return HttpResponse("<script>alert('Password Must be Equal');window.location='/' </script>")
    return HttpResponse("<script>alert('invalid');window.location='/' </script>")



@login_required(login_url='/')
@never_cache
def admin_home(request):
    return render(request,'admin/admin_home.html')

def logouts(request):
    logout(request)
    return HttpResponse("<script>alert('logged out');window.location='/';</script>")

@login_required(login_url='/')
@never_cache
def add_department(request):
    return render(request,'admin/add_department.html')
@login_required(login_url='/')
@never_cache
def add_dept_post(request):
    name=request.POST['textfield']

    obj=department()
    obj.name=name
    obj.save()
    return HttpResponse("<script>alert('added');window.location='/admin_home';</script>")

@login_required(login_url='/')
@never_cache
def view_department(request):
    data=department.objects.all()
    return render(request,'admin/view_department.html',{'data':data})
@login_required(login_url='/')
@never_cache
def edit_department(request,id):
    data=department.objects.get(id=id)
    return render(request,'admin/edit_department.html',{'data':data,'id':id})
@login_required(login_url='/')
@never_cache
def edit_dept_post(request,id):
    name = request.POST['textfield']
    department.objects.filter(id=id).update(name=name)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home';</script>")
@login_required(login_url='/')
@never_cache
def delete_department(request,id):
    department.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_department' </script>")

@login_required(login_url='/')
@never_cache
def add_course(request,id):
    return render(request,'admin/add_course.html',{'id':id})
@login_required(login_url='/')
@never_cache
def add_course_post(request,id):
    name=request.POST['textfield']
    duration= request.POST['textfield2']
    description=request.POST['textarea']

    obj=course()
    obj.name=name
    obj.duration=duration
    obj.description=description
    obj.DEPARTMENT_id=id
    obj.save()
    return HttpResponse("<script>alert('course added');window.location='/view_department' </script>")
@login_required(login_url='/')
@never_cache
def view_course(request):
    data = course.objects.all()
    return render(request,'admin/view_course.html', {'data': data})
@login_required(login_url='/')
@never_cache
def edit_course(request,id):
    data = course.objects.get(id=id)
    return render(request, 'admin/edit_course.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache
def edit_course_post(request,id):
     name = request.POST['textfield']
     duration=request.POST['textfield2']
     description=request.POST['textarea']
     course.objects.filter(id=id).update(name=name,duration=duration,description=description)
     return HttpResponse("<script>alert('edited successfully');window.location='/' </script>")
@login_required(login_url='/')
@never_cache

def delete_course(request,id):
    course.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_course' </script>")
@login_required(login_url='/')
@never_cache
def add_course_fee(request,id):
    return render(request, 'admin/add_course_fee.html',{'id':id})
@login_required(login_url='/')
@never_cache
def add_course_fee_post(request,id):
    amount=request.POST['textfield']
    due_date=request.POST['textfield2']
    sem=request.POST['textfield3']


    obj=course_fee()
    obj.amount=amount
    obj.due_date=due_date
    obj.COURSE_id=id
    obj.semester=sem
    obj.save()
    return HttpResponse("<script>alert('course fee added');window.location='/view_course' </script>")

@login_required(login_url='/')
@never_cache
def view_course_fee(request):
    data = course_fee.objects.all()
    return render(request,'admin/view_course_fee.html', {'data': data})

@login_required(login_url='/')
@never_cache
def edit_course_fee(request,id):
    data=course_fee.objects.get(id=id)
    return render(request, 'admin/edit_course_fee.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache
def edit_course_fee_post(request,id):
    amount = request.POST['textfield']
    due_date = request.POST['textfield2']
    semester = request.POST['textfield3']
    course_fee.objects.filter(id=id).update(amount=amount, due_date=due_date,semester=semester)
    return HttpResponse("<script>alert('edited successfully');window.location='/' </script>")
@login_required(login_url='/')
@never_cache
def delete_course_fee(request,id):
    course_fee.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_course_fee' </script>")

def add_bus(request):
    return render(request, 'admin/add_bus.html')

def add_bus_post(request):
    bus_number = request.POST['textfield']
    capacity = request.POST['textfield2']
    driver_name = request.POST['textfield3']
    contact_no = request.POST['textfield4']
    password=str(random.randint(1000,9999))
    print(password)
    z=User.objects.filter(username=bus_number)
    if z.exists():
       return HttpResponse("<script>alert('already registered');window.location='/' </script>")
    else:

      obj1=User()
      obj1.username=bus_number
      obj1.password=make_password(password)
      obj1.save()

      obj1.groups.add(Group.objects.get(name='bus'))

      obj=bus()
      obj.bus_number=bus_number
      obj.capacity=capacity
      obj.driver_name=driver_name
      obj.contact_no=contact_no
      obj.status="Running"
      obj.LOGIN_id=obj1.id
      obj.save()
      return HttpResponse("<script>alert('Bus added');window.location='/add_bus' </script>")

def view_bus(request):
    data = bus.objects.all()
    return render(request,'admin/view_bus.html',{'data': data})


def edit_bus(request,id):
    data = bus.objects.get(id=id)
    return render(request, 'admin/edit_bus.html', {'data': data, 'id': id})


def edit_bus_post(request,id):
    bus_number= request.POST['textfield']
    capacity= request.POST['textfield2']
    driver_name= request.POST['textfield3']
    contact_no= request.POST['textfield4']

    bus.objects.filter(id=id).update(bus_number=bus_number,capacity=capacity,driver_name=driver_name,contact_no=contact_no)


    return HttpResponse("<script>alert('edited successfully');window.location='/' </script>")


def delete_bus(request,id):
    bus.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_bus' </script>")
@login_required(login_url='/')
@never_cache
def add_bus_route(request,id):
    return render(request, 'admin/add_bus_route.html',{'id':id})
@login_required(login_url='/')
@never_cache
def add_bus_route_post(request,id):
    start_point= request.POST['textfield']
    end_point= request.POST['textfield2']
    fee= request.POST['textfield3']
    time= request.POST['textfield4']

    obj = bus_route()
    obj.start_point = start_point
    obj.end_point = end_point
    obj.fee = fee
    obj.time = time
    obj.BUS_id = id
    obj.save()
    return HttpResponse("<script>alert('bus route added');window.location='/admin_home' </script>")
@login_required(login_url='/')
@never_cache
def view_bus_route(request):
    data = bus_route.objects.all()
    return render(request,'admin/view_bus_route.html',{'data': data})

@login_required(login_url='/')
@never_cache
def edit_bus_route(request, id):
    data = bus_route.objects.get(id=id)
    return render(request, 'admin/edit_bus_route.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache

def edit_bus_route_post(request, id):
    start_point = request.POST['textfield']
    end_point = request.POST['textfield2']
    fee = request.POST['textfield3']
    time = request.POST['textfield4']
    bus_route.objects.filter(id=id).update(start_point=start_point, end_point=end_point,fee=fee,time=time)
    return HttpResponse("<script>alert('edited successfully');window.location='/' </script>")

@login_required(login_url='/')
@never_cache
def delete_bus_route(request,id):
    bus_route.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_home' </script>")

def add_student(request):
    data=course.objects.all()
    data1=bus.objects.all()
    return render(request, 'admin/add_student.html',{'data':data,"data1":data1})


def add_student_post(request):
    name = request.POST['textfield']
    admission_no = request.POST['textfield2']
    phone_no = request.POST['textfield3']
    email = request.POST['textfield4']
    place = request.POST['textfield5']
    post = request.POST['textfield6']
    pin = request.POST['textfield7']
    course = request.POST['jumpMenu']
    semester=request.POST['select']
    bus=request.POST['bus']
    password =str(random.randint(0000,9999))
    print(password)
    pwd1 = password

    if User.objects.filter(username = email).exists():
        return HttpResponse("<script>alert('Student already added');window.location='/admin_home'</script>")

    obj1 = User()
    obj1.username = email
    obj1.password = make_password(password)
    obj1.save()
    obj1.groups.add(Group.objects.get(name ='student'))

    obj = student()
    obj.name = name
    obj.admission_no = admission_no
    obj.phone_no = phone_no
    obj.email = email
    obj.place = place
    obj.post = post
    obj.pin = pin
    obj.semester=semester
    obj.COURSE_id = course
    obj.BUS_id=bus
    obj.LOGIN_id= obj1.id
    obj.save()

    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart

    # ✅ Gmail credentials (use App Password, not real password)
    sender_email = "campusfee@gmail.com"
    receiver_email = email  # change to actual recipient
    app_password = "ccfi kibf kyhf ipqa"  # App Password from Google
    pwd = str(random.randint(1100, 9999))  # Example password to send
    print(pwd, "OTP")
    request.session['otp'] = pwd1
    request.session['email'] = email

    # Setup SMTP
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, app_password)

    # Create the email
    msg = MIMEMultipart("alternative")
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = "Your Password"

    # Plain text (backup)
    # text = f"""
    # Hello,

    # Your password for Smart Donation Website is: {pwd}

    # Please keep it safe and do not share it with anyone.
    # """

    # HTML (attractive)
    html = f"""
           <html>
             <body style="font-family: Arial, sans-serif; color: #333;">
               <h2 style="color:#2c7be5;">Campusfee</h2>
               <p>Hello,</p>
               <p>Your password is:</p>
               <p style="padding:10px; background:#f4f4f4; 
                         border:1px solid #ddd; 
                         display:inline-block;
                         font-size:18px;
                         font-weight:bold;
                         color:#2c7be5;">
                 {pwd1}
               </p>
               <p>Please keep it safe and do not share it with anyone.</p>
               <hr>
               <small style="color:gray;">This is an automated email from campusfee System.</small>
             </body>
           </html>
           """

    # Attach both versions
    # msg.attach(MIMEText(text, "plain"))
    msg.attach(MIMEText(html, "html"))

    # Send email
    server.send_message(msg)
    print("✅ Email sent successfully!")

    # Close connection
    server.quit()


    return HttpResponse("<script>alert('Student added');window.location='/admin_home'</script>")

def view_student(request):
    data = student.objects.all()
    return render(request, 'admin/view_student.html', {'data': data})

def edit_student(request,id):
    data = student.objects.get(id=id)
    data2=course.objects.filter()
    return render(request, 'admin/edit_student.html', {'data': data, 'id': id,'data2':data2})


def edit_student_post(request,id):
    name = request.POST['textfield']
    admission_no = request.POST['textfield2']
    phone_no = request.POST['textfield3']
    email = request.POST['textfield4']
    place=request.POST['textfield5']
    post = request.POST['textfield6']
    pin = request.POST['textfield7']
    semester=request.POST['select']
    student.objects.filter(id=id).update(name=name,admission_no=admission_no,phone_no=phone_no,email=email,place=place,post=post,pin=pin,semester=semester)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home';</script>")


def delete_student(request,id):
    student.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_home';</script>")


@login_required(login_url='/')
@never_cache
def add_parent(request,id):
    return render(request, 'admin/add_parent.html',{'id':id})
@login_required(login_url='/')
@never_cache
def add_parent_post(request,id):
    name = request.POST['textfield']
    phone_no = request.POST['textfield2']
    email = request.POST['textfield3']
    place = request.POST['textfield4']
    post = request.POST['textfield5']
    pin = request.POST['textfield6']

    obj = parent()
    obj.name = name
    obj.phone_no = phone_no
    obj.email = email
    obj.place = place
    obj.post = post
    obj.pin = pin
    obj.STUDENT_id=id
    obj.save()
    return HttpResponse("<script>alert('parent  added');window.location='/admin_home';</script>")
@login_required(login_url='/')
@never_cache
def view_parent(request):
    data = parent.objects.all()
    return render(request, 'admin/view_parent.html', {'data': data})
@login_required(login_url='/')
@never_cache

def edit_parent(request,id):
    data = parent.objects.get(id=id)
    return render(request, 'admin/edit_parent.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache

def edit_parent_post(request,id):
    name = request.POST['textfield']
    phone_no = request.POST['textfield2']
    email = request.POST['textfield3']
    place=request.POST['textfield4']
    post = request.POST['textfield5']
    pin = request.POST['textfield6']
    course = request.POST['jumpMenu']
    student.objects.filter(id=id).update(name=name,phone_no=phone_no,email=email,place=place,post=post,pin=pin,course=course)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home' </script>")

@login_required(login_url='/')
@never_cache
def delete_parent(request,id):
    parent.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_home' </script>")

@login_required(login_url='/')
@never_cache
def add_notification_college_fee(request,id):
    data=course_fee.objects.filter(COURSE_id=id)
    return render(request, 'admin/add_notification_college_fee.html',{'id':id,'data':data})

@login_required(login_url='/')
@never_cache
def add_notification_college_fee_post(request,id):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    due_date = request.POST['textfield3']
    fine = request.POST['textfield4']
    fine_due_date = request.POST['textfield5']
    course_fees=request.POST['select']

    amount = course_fee.objects.get(id=course_fees).amount

    obj = notification_college_fee()
    obj.from_date = from_date
    obj.COURSE_FEE_id=course_fees
    obj.to_date = to_date
    obj.due_date = due_date
    obj.fine = fine
    obj.fine_due_date = fine_due_date
    obj.COURSE_id = id
    obj.save()

    sem = course_fee.objects.get(id=course_fees).semester
    data = student.objects.filter(COURSE_id=id)
    for i in data:
        if college_payment.objects.filter(notification_college_fee__COURSE_FEE__semester=sem,STUDENT_id=i.id).exists():
            pass
        else:
            obj2 = college_payment()
            obj2.status = "pending"
            obj2.amount = amount
            obj2.type = "college fee"
            obj2.date = datetime.datetime.now().date()
            obj2.STUDENT_id = i.id
            obj2.notification_college_fee_id = obj.id
            obj2.save()
    return HttpResponse("<script>alert('notification college fee added');window.location='/admin_home' </script>")

def update_sem(request):
    cou=course.objects.all()
    return render(request,'admin/update_sem.html',{'cou':cou})

def update_sem_post(request):
    cour=request.POST['select']
    from_sem=request.POST['from_sem']
    to_sem=request.POST['to_sem']
    student.objects.filter(COURSE=cour,semester=from_sem).update(semester=to_sem)
    return HttpResponse("<script>alert('semester updated');window.location='/admin_home' </script>")




@login_required(login_url='/')
@never_cache
def view_notification_college_fee_admin(request):
    data = notification_college_fee.objects.all()
    return render(request, 'admin/view_notification_college_fee.html', {'data': data})
@login_required(login_url='/')
@never_cache
def delete_notification_college_fee(request,id):
    notification_college_fee.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_home' </script>")
@login_required(login_url='/')
@never_cache
def edit_notification_college_fee(request,id):
    data = notification_college_fee.objects.get(id=id)
    return render(request, 'admin/edit_notification_college_fee.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache
def edit_notification_college_fee_post(request,id):
    from_date = request.POST['textfield']
    to_date=request.POST['textfield2']
    due_date=request.POST['textfield3']
    fine=request.POST['textfield4']
    amount=request.POST['textfield8']
    fine_due_date=request.POST['textfield5']
    notification_college_fee.objects.filter(id=id).update(from_date=from_date,to_date=to_date,due_date=due_date,fine=fine,fine_due_date=fine_due_date,amount=amount)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home' </script>")
@login_required(login_url='/')
@never_cache
def add_notification_college_bus_fee(request,id):
    return render(request, 'admin/add_notification_college_bus_fee.html',{'id':id})
@login_required(login_url='/')
@never_cache
def add_notification_college_bus_fee_post(request,id):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    due_date = request.POST['textfield3']
    fine = request.POST['textfield4']
    fine_due_date = request.POST['textfield5']
    amount = request.POST['textfield8']

    obj = notification_college_bus_fee()
    obj.from_date = from_date
    obj.to_date = to_date
    obj.due_date = due_date
    obj.fine = fine
    obj.fine_due_date = fine_due_date
    obj.amount=amount
    obj.BUS_id = id
    obj.save()

    data=student.objects.filter(BUS_id=id)
    for i in data:
        obj=bus_payment()
        obj.STUDENT_id=i.id
        obj.status="pending"
        obj.amount=amount
        obj.type="bus fee"
        obj.date=datetime.datetime.now().date()
        obj.save()
    return HttpResponse("<script>alert('notification college fee added');window.location='/admin_home' </script>")

@login_required(login_url='/')
@never_cache
def view_notification_college_bus_fee_admin(request):
    data = notification_college_bus_fee.objects.all()
    return render(request, 'admin/view_notification_college_bus_fee.html', {'data': data})
@login_required(login_url='/')
@never_cache
def delete_notification_college_bus_fee(request,id):
    notification_college_bus_fee.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/admin_home' </script>")
@login_required(login_url='/')
@never_cache
def edit_notification_college_bus_fee(request,id):
    data = notification_college_bus_fee.objects.get(id=id)
    return render(request, 'admin/edit_notification_college_bus_fee.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache
def edit_notification_college_bus_fee_post(request,id):
    from_date = request.POST['textfield']
    to_date = request.POST['textfield2']
    due_date = request.POST['textfield3']
    fine = request.POST['textfield4']
    fine_due_date = request.POST['textfield5']
    amount=request.POST['textfield8']
    notification_college_bus_fee.objects.filter(id=id).update(from_date=from_date, to_date=to_date, due_date=due_date, fine=fine, fine_due_date=fine_due_date,amount=amount)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home' </script>")

@login_required(login_url='/')
@never_cache
def view_bus_payment(request):

    crs = course.objects.all()
    data = college_payment.objects.filter(status='paid', type="bus fee").order_by("-id")

    if request.method == "POST":
        selected_course = request.POST.get('select')

        if selected_course:
            data = data.filter(STUDENT__COURSE__id=selected_course)

    return render(request, 'admin/view_bus_payment.html', {
        'data': data,
        'crs': crs
    })
@login_required(login_url='/')
@never_cache
def view_bus_payment_post(request):
    crs=request.POST['select']
    data=college_payment.objects.filter(status='paid',type='bus fee',STUDENT__COURSE_id=crs).order_by("-id")
    return render(request,'admin/view_bus_payment.html',{'data':data})

from django.shortcuts import render
import datetime
from .models import student, college_payment, course  # Adjust imports as needed

def view_college_payment(request):
    """
    View to display all paid college fee transactions.
    Optional course filter available via POST 'select'.
    """
    # Get selected course if any
    sel_crs = request.POST.get('select')
    if sel_crs:
        students = student.objects.filter(COURSE_id=sel_crs)
    else:
        students = student.objects.all()

    payment_data = []

    for s in students:
        # Get all paid college fee payments for this student
        payments = college_payment.objects.filter(
            STUDENT=s,
            type="college fee",
            status='paid'
        ).order_by('-date')

        for p in payments:
            # Attach student info to payment for template
            p.student_name = s.name
            payment_data.append(p)

    crs = course.objects.all()
    return render(
        request,
        'admin/view_college_payment.html',
        {
            'data': payment_data,
            'crs': crs,
            'selected_course': sel_crs
        }
    )
@login_required(login_url='/')
@never_cache
def add_general_notification(request):
    return render(request, 'admin/general_notification.html')
@login_required(login_url='/')
@never_cache
def add_general_notification_post(request):
    title=request.POST['textfield']
    description= request.POST['textarea']

    obj=notification()
    obj.title=title
    obj.description=description
    obj.date=datetime.datetime.now().date()
    obj.save()
    return HttpResponse("<script>alert('general notification added');window.location='/view_general_notification' </script>")


@login_required(login_url='/')
@never_cache
def view_general_notification(request):
    data = notification.objects.all()
    return render(request,'admin/view_notification.html',{'data': data})

@login_required(login_url='/')
@never_cache
def deletegene(request,id):
    notification.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_general_notification' </script>")



@login_required(login_url='/')
@never_cache
def view_pending_course_fee(request):
    pending_students = college_payment.objects.filter(status='pending')
    # # return render(request,"admin/view_pending_course_fee.html",{'data':data})
    # today = datetime.date.today()
    # current_month = today.strftime("%Y-%m")
    # pending_students = []
    # students = student.objects.all()
    # for s in students:
    #     data = college_payment.objects.filter(
    #         STUDENT=s, type="college fee", status='paid'
    #     ).order_by("-id")
    #     is_paid=False
    #     if len(data)>0:
    #         data=data[0]
    #         print(s.id, current_month, data.date)
    #         if current_month in str(data.date):
    #             is_paid = True
    #         else:
    #             is_paid = False
    #     else:
    #         is_paid = False
    #
    #     if not is_paid:
    #         #student not paid current month course fee
    #         data2 = course_fee.objects.filter(COURSE_id=s.COURSE_id, semester=s.semester)
    #         if data2.exists():
    #             data2 = notification_college_fee.objects.filter(COURSE_id=s.COURSE_id, COURSE_FEE__semester=s.semester)
    #             if data2.exists():
    #                 # student sem fees data existing or not
    #                 s.amount = data2[0].COURSE_FEE.amount
    #                 pending_students.append(s)
    #         else:
    #             # payment not done because fee details not provided
    #             pass

    # print(pending_students)
    crs=course.objects.all()
    return render(
        request,
        'admin/view_pending_course_fee.html',
        {'data': pending_students, "crs":crs}
    )

@login_required(login_url='/')
@never_cache
def view_pending_course_fee_post(request):
    pending_students = college_payment.objects.filter(status='pending',STUDENT__COURSE_id=request.POST['select'])

    crs = course.objects.all()
    return render(
        request,
        'admin/view_pending_course_fee.html',
        {'data': pending_students, "crs": crs}
    )

@login_required(login_url='/')
@never_cache
def view_pending_bus_fee(request):
    today = datetime.date.today()
    current_month = today.strftime("%Y-%m")
    pending_students = []

    if notification_college_bus_fee.objects.filter().exists():

        # Optional: check if a course is selected via POST
        sel_crs = request.POST.get('select')  # Use .get to avoid KeyError
        if sel_crs:
            students = student.objects.filter(COURSE_id=sel_crs)
        else:
            students = student.objects.all()

        for s in students:
            # Check for bus fee payments in current month
            bus_fee_payments = college_payment.objects.filter(
                STUDENT=s,
                type="bus fee",
                status='paid'
            )

            is_paid = any(current_month in str(payment.date) for payment in bus_fee_payments)

            if not is_paid:
                # Student hasn't paid bus fee for current month
                # Get valid bus pass with future expiry date
                future_passes = bus_pass.objects.filter(
                    STUDENT=s,
                    expiry_date__gt=today
                ).order_by('expiry_date')

                if future_passes.exists():
                    amt = future_passes[0].BUS_ROUTE.fee
                else:
                    # If no future pass, get the latest pass if exists
                    bs_pass = bus_pass.objects.filter(STUDENT=s).order_by('-id')
                    if bs_pass.exists():
                        amt = bs_pass[0].BUS_ROUTE.fee
                    else:
                        amt = "Pass not taken"

                s.amount = amt
                pending_students.append(s)

        crs = course.objects.all()
        return render(
            request,
            'admin/view_pending_bus_fee.html',
            {'data': pending_students, 'crs': crs}
        )
    crs = course.objects.all()
    return render(
        request,
        'admin/view_pending_bus_fee.html',
    )
@login_required(login_url='/')
@never_cache
def view_pending_bus_fee_post(request):
    today = datetime.date.today()
    current_month = today.strftime("%Y-%m")
    pending_students = []
    sel_crs=request.POST['select']

    students = student.objects.filter(COURSE_id=sel_crs)

    for s in students:
        # Check for bus fee payments in current month
        bus_fee_payments = college_payment.objects.filter(
            STUDENT=s,
            type="bus fee",  # Changed from "college fee" to "bus fee"
            status='paid'
        )

        is_paid = False
        for payment in bus_fee_payments:
            if current_month in str(payment.date):  # Check if paid in current month
                is_paid = True
                break

        if not is_paid:
            # Student hasn't paid bus fee for current month
            # Get valid bus pass with future expiry date
            future_passes = bus_pass.objects.filter(
                STUDENT=s,
                expiry_date__gt=today  # Only passes with future expiry dates
            ).order_by('expiry_date')  # Order by expiry date to get the most relevant one

            if not future_passes.exists():
                # Get the pass with the furthest expiry date
                bs_pass=bus_pass.objects.filter(
                STUDENT=s).order_by('-id')      #   take last bus pass

                if bs_pass.exists():
                    BUS_PASS=bs_pass[0].BUS_ROUTE.fee
                    s.BUS_PASS = BUS_PASS

                    amt=bs_pass[0].BUS_ROUTE.fee
                else:
                    amt="Pass not taken"
                s.amount=amt

                pending_students.append(s)

    crs=course.objects.all()
    return render(
        request,
        'admin/view_pending_bus_fee.html',  # Changed template name
        {'data': pending_students, 'crs':crs}
    )

@login_required(login_url='/')
@never_cache
def view_complaint(request):
    data = complaint.objects.all()
    return render(request, 'admin/view_complaint.html', {'data': data})
@login_required(login_url='/')
@never_cache
def send_reply(request,id):
    return render(request, 'admin/send_reply.html',{'id':id})
@login_required(login_url='/')
@never_cache
def send_reply_post(request,id):
    reply=request.POST['textarea']
    complaint.objects.filter(id=id).update(reply=reply,reply_date=datetime.datetime.now().date())
    return HttpResponse("<script>alert('send reply');window.location='/view_complaint' </script>")
@login_required(login_url='/')
@never_cache
def add_digital_notice_board(request):
    return render(request,'admin/add_digital_notice_board.html')
@login_required(login_url='/')
@never_cache
def add_digital_notice_board_post(request):
    title=request.POST['textfield']
    content=request.POST['textarea']
    date=request.POST['textfield2']

    obj=digital_notice_board()
    obj.title=title
    obj.content=content
    obj.date=date
    obj.save()
    return HttpResponse("<script>alert('added');window.location='/admin_home' </script>")
@login_required(login_url='/')
@never_cache
def view_digital_notice_board(request):
    data = digital_notice_board.objects.all()
    return render(request, 'admin/view_digital_notice_board.html', {'data': data})


@login_required(login_url='/')
@never_cache
def edit_digital_notice_board(request,id):
    data = digital_notice_board.objects.get(id=id)
    return render(request, 'admin/edit_digital_notice_board.html', {'data': data, 'id': id})
@login_required(login_url='/')
@never_cache
def edit_digital_notice_board_post(request,id):
    title = request.POST['textfield']
    content=request.POST['textarea']
    date=request.POST['textfield2']
    digital_notice_board.objects.filter(id=id).update(title=title,content=content,date=date)
    return HttpResponse("<script>alert('edited successfully');window.location='/admin_home' </script>")

@login_required(login_url='/')
@never_cache
def delete_digital_notice_board(request,id):
    digital_notice_board.objects.filter(id=id).delete()
    return HttpResponse("<script>alert('deleted successfully');window.location='/view_digital_notice_board' </script>")

@login_required(login_url='/')
@never_cache
def chatt(request, u):
    request.session['head'] = "CHAT"
    request.session['uid'] = u
    return render(request, 'admin/chat.html', {'u': u})


def chatsnd(request, u):
    m = request.POST.get('m', '').strip()
    # Create and save chat message
    obj = chat(
        date=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # Added time
        type='admin',
        # DOCTOR_id=request.session['did'],
        USER_id=request.session['uid'],
        message=m
    )
    obj.save()

    return JsonResponse({"status": "ok", "message_id": obj.id})


def chatrply(request):
    last_id = request.POST.get('last_id', 0)
    try:
        last_id = int(last_id)
    except ValueError:
        last_id = 0

    # Get messages with proper ordering and filtering
    messages = chat.objects.filter(
        # DOCTOR=request.session['did'],
        USER=request.session['uid'],
        id__gt=last_id  # Only get messages newer than last_id
    ).order_by('id')  # Ensure chronological order

    v = []
    for i in messages:
        v.append({
            'id': i.id,  # Include message ID for tracking
            'type': i.type,
            'chat': i.message,
            'selimage': '',  # You can add actual image paths here
            'uimage': '',  # You can add actual image paths here
            'date': i.date,
        })

    return JsonResponse({
        "status": "ok",
        "data": v,
        "count": len(v),
        "last_id": messages.last().id if messages else last_id
    })




def update_bus_status(request):
    id=request.POST['bid']
    status=request.POST['status']
    bus.objects.filter(id=id).update(status=status)
    return JsonResponse({'status':'ok'})

def update_bus_loc(request):
    bid=request.POST['bid']
    lati=request.POST['lati']
    logi=request.POST['logi']
    bus.objects.filter(id=bid).update(latitude=lati, longitude=logi)
    return JsonResponse({'status': 'ok'})


#---------------------------PARENT/STUDENT--------------------------------------------

def view_allcated_bus(request):


    bid=request.POST['bid']
    data=bus.objects.filter(id=bid)
    message=[]
    for i in data:
        message.append({
            "id":i.id,
            "status":i.status,
            "bus_number":i.bus_number,
            "capacity":i.capacity,
            "driver_name":i.driver_name,
            "contact_no":i.contact_no
        })
        print(message)
    return JsonResponse({'status':'ok','data':message})



def view_bus_notice_board(request):
    data=digital_notice_board.objects.all()
    message=[]
    for i in data:
        message.append({
            "id":i.id,
            "title":i.title,
            "content":i.content,
            "date":i.title
        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})


def student_course_fees(request):
    sid=request.POST["sid"]
    cid=student.objects.get(id=sid).COURSE_id
    data=course_fee.objects.filter(COURSE_id=cid,semester=student.objects.get(id=sid).semester)
    message=[]
    for i in data:
        if college_payment.objects.filter(STUDENT=sid,STUDENT__semester=i.semester).exists():
            pass
        else:
            message.append({
            "id": i.id,
            "amount":i.amount,
            "status":i.status,
            "due_date":i.due_date,
            "course_name":i.COURSE.name,
            "course_duration":i.COURSE.duration,
            "course_description":i.COURSE.description,
            "department_name":i.COURSE.DEPARTMENT.name,
            "sem":i.semester

        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})

def student_bus_fees(request):
    data=bus_route.objects.all()
    message=[]
    for i in data:
        message.append({
            "id": i.id,
            "fee":i.amount,
            "due_date":i.due_date,

        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})


def view_student_bus(request):
    sid=request.POST['sid']
    bid=student.objects.get(id=sid).BUS_id
    data=bus.objects.filter(id=bid)
    message=[]
    for i in data:
        message.append({
            "id":i.id,
            "bus_status":i.status,
            "bus_number":i.bus_number,
            "bus_capacity":i.capacity,
            "bus_driver_name":i.driver_name,
            "bus_contact_no":i.contact_no,
            "latitude":i.latitude,
            "longitude":i.longitude
        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})


# def view_notification_college_fee(request):
#     sid=request.POST['sid']
#     cid=student.objects.get(id=sid).COURSE_id
#     data=notification_college_fee.objects.filter(COURSE_id=cid)
#     message=[]
#     for i in data:
#         if college_payment.objects.filter(STUDENT_id=sid,status='paid').exists():
#             pass
#         else:
#             message.append({
#                 "id": i.id,
#                 "from_date": i.from_date,
#                 "to_date": i.to_date,
#                 "course": i.COURSE.name,
#                 "due_date": i.due_date,
#                 "fine": i.fine,
#                 "fine_due_date": i.fine_due_date,
#                 "amount": i.amount,
#
#             })
#         print(message)
#     return JsonResponse({'status':'ok','data':message})
#

def view_notification_college_fee(request):
    print("KIII")
    sid = request.POST['sid']

    data = college_payment.objects.filter(STUDENT_id=sid,status='pending')
    print(data,"klk")
    message = []

    for j in data:
        print(j.STUDENT.COURSE_id)
        i = notification_college_fee.objects.filter(COURSE=j.STUDENT.COURSE_id).order_by('-id')[0]
        print(i.COURSE.id)
        message.append({
            "id": i.id,
            "from_date": i.from_date,
            "to_date": i.to_date,
            "course": i.COURSE.name,
            "due_date": i.due_date,
            "fine": i.fine,
            "fine_due_date": i.fine_due_date,
            "amount": i.COLLEGE_FEE.amount,
            "paid": "pending"
        })
    print(message)

    return JsonResponse({'status': 'ok', 'data': message})


def view_college_payment_historyy(request):
    sid = request.POST['sid']


    payments = college_payment.objects.filter(
        STUDENT_id=sid,
        type="college fee",
        status='paid'
    ).order_by('-date')

    data = []

    for p in payments:
        data.append({
            "id": p.id,
            "student_name": p.STUDENT.name,
            "admission_no": p.STUDENT.admission_no,
            "type": p.type,
            "amount": p.amount,
            "date": p.date,
            "status": p.status,
        })

    return JsonResponse({
        "status": "ok",
        "data": data
    })







# def view_notification_college_fee(request):
#     sid = request.POST['sid']
#
#     student_obj = student.objects.get(id=sid)
#     course_id = student_obj.COURSE_id
#
#     # ✅ CHECK IF STUDENT HAS PAID COLLEGE FEE
#     paid = college_payment.objects.filter(
#         STUDENT_id=sid,
#         status='paid',
#         type='college_fee'
#     ).exists()
#
#     # ✅ IF PAID → SEND EMPTY LIST (TABLE WILL DISAPPEAR)
#     if paid:
#         return JsonResponse({
#             'status': 'ok',
#             'data': []
#         })
#
#     # ✅ ELSE → SEND NOTIFICATIONS
#     fees = notification_college_fee.objects.filter(COURSE_id=course_id)
#
#     message = []
#
#     for f in fees:
#         message.append({
#             "id": f.id,
#             "from_date": f.from_date,
#             "to_date": f.to_date,
#             "due_date": f.due_date,
#             "fine": f.fine,
#             "fine_due_date": f.fine_due_date,
#             "course": f.COURSE.name,
#             "amount": f.amount,
#             "payment_status": "0"   # 🔥 REQUIRED BY FLUTTER
#         })
#
#     return JsonResponse({
#         'status': 'ok',
#         'data': message
#     })




def view_notification_college_bus_fee(request):
    sid=request.POST['sid']
    bid=student.objects.get(id=sid).BUS_id
    data=notification_college_bus_fee.objects.filter(BUS_id=bid).order_by("-id")
    message=[]
    for i in data:

        if college_payment.objects.filter(STUDENT_id=sid, date__gte=i.from_date, date__lte=i.to_date, type="bus fee").exists():
            stat="paid"
        else:
            stat="not paid"

        message.append({
            "id": i.id,
            "from_date": i.from_date,
            "to_date": i.to_date,
            "due_date": i.due_date,
            "fine": i.fine,
            "fine_due_date": i.fine_due_date,
            "amount": i.amount,
            "status":stat

        })
        print(message)
    return JsonResponse({'status':'ok','data':message})

def view_notification_college_fee_new(request):
    sid=request.POST['sid']
    print(sid,"op")
    cid=student.objects.get(id=sid).COURSE_id
    sem=student.objects.get(id=sid).semester
    print(cid,sem)
    data=college_payment.objects.filter(notification_college_fee__COURSE_FEE__COURSE_id=cid,notification_college_fee__COURSE_FEE__semester__lte=sem,STUDENT=sid,status='pending').order_by("-id")
    print(data,"OP")
    message=[]
    for i in data:
        try:
            if i.status == 'pending':

                message.append({
                    "id": i.id,
                    "course": i.notification_college_fee.COURSE_FEE.COURSE.name,
                    "from_date": i.notification_college_fee.from_date,
                    "to_date": i.notification_college_fee.to_date,
                    "due_date": i.notification_college_fee.due_date,
                    "fine": i.notification_college_fee.fine,
                    "fine_due_date": i.notification_college_fee.fine_due_date,
                    "amount": i.notification_college_fee.COURSE_FEE.amount,
                    "status": 'not paid',
                    "nid": i.id
                })
            else:
                message.append({
                    "id": i.id,
                    "course": i.notification_college_fee.COURSE_FEE.COURSE.name,
                    "from_date": i.notification_college_fee.from_date,
                    "to_date": i.notification_college_fee.to_date,
                    "due_date": i.notification_college_fee.due_date,
                    "fine": i.notification_college_fee.fine,
                    "fine_due_date": i.notification_college_fee.fine_due_date,
                    "amount": i.notification_college_fee.COURSE_FEE.amount,
                    "status": i.status,
                    "nid": i.id

                })
        except Exception as e:
            print(e,"op")
        print(message)
    return JsonResponse({'status':'ok','data':message})


def view_reply(request):
    data=complaint.objects.all()
    message=[]
    for i in data:
        message.append({
            "id":i.id,
            "description":i.description,
            "date":i.date,
            "reply":i.reply,
            "reply_date":i.reply_date,


        })
        print(message)
    return JsonResponse({'status':'ok','data':message})


def loginnn(request):
    username = request.POST['username']
    password = request.POST['password']
    data = authenticate(request, username=username, password=password)
    if data is not None:
        login(request, data)
        if  data.groups.filter(name="bus").exists():
            bid=bus.objects.get(LOGIN=request.user.id).id
            return JsonResponse({'status':'ok','bid':bid,'type':'bus'})
        if data.groups.filter(name="student").exists():
            sid=student.objects.get(LOGIN=request.user.id).id
            name=student.objects.get(LOGIN=request.user.id).name
            return JsonResponse({'status':'ok','sid':str(sid),'type':'student',"name":name})
        else:
            return JsonResponse({'status': 'invalid'})
    else:
        return JsonResponse({'status': 'invalid'})

def send_complaint(request):
    sid=request.POST['sid']
    description=request.POST['complaint']
    obj=complaint()
    obj.description=description
    obj.date=datetime.datetime.now().date()
    obj.STUDENT_id=sid
    obj.reply='pending'
    obj.save()
    return JsonResponse({'status':'ok'})


def change_password_student(request):
    sid=request.POST['sid']
    lid=student.objects.get(id=sid).LOGIN_id
    confirm=request.POST['confirm_password']
    User.objects.filter(id=lid).update(password=
        make_password(confirm)
    )
    return JsonResponse({'status':'ok'})

def view_notice_board(request):
    data = digital_notice_board.objects.all()
    message = []
    for i in data:
        message.append({
            "id": i.id,
            "title": i.title,
            "content": i.content,
            "date": i.date,
        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})



def change_password_bus(request):
    bid=request.POST['bid']
    lid=bus.objects.get(id=bid).LOGIN_id
    confirm=request.POST['confirm_password']
    User.objects.filter(id=lid).update(password=
        make_password(confirm)
    )
    return JsonResponse({'status':'ok'})


def view_pending_college_fees(request):
    data = digital_notice_board.objects.all()
    message = []
    for i in data:
        message.append({

         "id": i.id,
        "course": i.COURSE.name,
        "from_date": i.from_date,
        "to_date": i.to_date,
        "due_date": i.due_date,
        "fine": i.fine,
        "fine_due_date": i.fine_due_date,
        "amount": i.amount
    })

    return JsonResponse({
        "status": "ok",
        "data": message
    })



def viewmorepayment(request):
    vmid = request.POST['vmid']
    data = college_payment.objects.filter(id = vmid)
    message = []
    for i in data:
        message.append({
            "id": i.id,
            "admission_no": i.STUDENT.admission_no,
            "course":i.STUDENT.COURSE.name,
            "semester":i.STUDENT.semester,
            "student_name": i.STUDENT.name,
            "type": i.type,
            "amount": i.amount,
            "date": i.date,
            "status": i.status,

        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})

def view_bus_payment_history(request):
    sid=request.POST['sid']
    data=college_payment.objects.filter(STUDENT_id=sid, type='bus fee', status="paid")
    message=[]
    for i in data:
        message.append({
            "id":i.id,
            "student_name":i.STUDENT.name,
            "type":i.type,
            "amount":i.amount,
            "date":i.date,
            "status":i.status,


        })
        print(message)
    return JsonResponse({'status':'ok','data':message})


def user_sendchat(request):
    FROM_id=request.POST['from_id']
    msg=request.POST['message']
    from  datetime import datetime
    c=chat()
    c.USER_id=FROM_id
    # c.TOID_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})

def user_viewchat(request):
    from_id=request.POST['from_id']
    l=[]
    data1=chat.objects.filter(USER_id=from_id).order_by('id')
    for res in data1:
        l.append({'id':res.id,'from':res.USER_id,'msg':res.message,'date':res.date})
    return JsonResponse({'status':"ok",'data':l})


def college_fee_payment(request):
    amount=request.POST['amount']
    obj=college_payment.objects.get(id=request.POST['nid'],type='college fee')
    obj.status='paid'
    obj.amount=amount
    obj.date=datetime.datetime.now().date()
    obj.save()
    return JsonResponse({'status':'ok'})


def college_bus_fee_payment(request):
    sid=request.POST['sid']
    amount=request.POST['amount']
    fee_type=request.POST['fee_type']
    obj=college_payment()
    obj.STUDENT_id=sid
    obj.type=fee_type
    obj.status='paid'
    obj.amount=amount
    obj.date=datetime.datetime.now().date()
    obj.save()
    if fee_type=="bus fee":
        stud_obj=student.objects.get(id=sid)
        # update bus pass
        import calendar
        # Get current date
        today = datetime.date.today()
        # Get last day of current month
        last_day = calendar.monthrange(today.year, today.month)[1]

        # Create last date of month
        last_date = datetime.date(today.year, today.month, last_day)

        print(last_date)  # Format: YYYY-MM-DD
        route_obj=bus_route.objects.filter(BUS_id=stud_obj.BUS_id)
        rid=route_obj[0].id
        obj=bus_pass()
        obj.STUDENT_id=sid
        obj.BUS=stud_obj.BUS
        obj.BUS_ROUTE_id=rid
        obj.issue_date=datetime.datetime.now().date()
        obj.expiry_date=last_date
        obj.status="paid"
        obj.save()
    return JsonResponse({'status':'ok'})

def updatelocation(request):
    user_id=request.POST['user_id']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    bus.objects.filter(id=user_id).update(latitude=latitude, longitude=longitude)
    print("Bus location updated successfully")
    return JsonResponse({'status': 'ok'})







#-----forget password web


def forgotpassword(request):
    return render(request,"forgotpassword.html")
def forgotpasswordbuttonclick(request):
    email = request.POST['textfield']
    if User.objects.filter(username=email).exists():
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart

        # ✅ Gmail credentials (use App Password, not real password)
        sender_email = "campusfee@gmail.com"
        receiver_email = email  # change to actual recipient
        app_password = "ccfi kibf kyhf ipqa"  # App Password from Google
        pwd = str(random.randint(1100,9999))  # Example password to send
        print(pwd,"OTP")
        request.session['otp'] = pwd
        request.session['email'] = email

        # Setup SMTP
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)

        # Create the email
        msg = MIMEMultipart("alternative")
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = "Your OTP"

        # Plain text (backup)
        # text = f"""
        # Hello,

        # Your password for Smart Donation Website is: {pwd}

        # Please keep it safe and do not share it with anyone.
        # """

        # HTML (attractive)
        html = f"""
        <html>
          <body style="font-family: Arial, sans-serif; color: #333;">
            <h2 style="color:#2c7be5;">Campusfee</h2>
            <p>Hello,</p>
            <p>Your OTP is:</p>
            <p style="padding:10px; background:#f4f4f4; 
                      border:1px solid #ddd; 
                      display:inline-block;
                      font-size:18px;
                      font-weight:bold;
                      color:#2c7be5;">
              {pwd}
            </p>
            <p>Please keep it safe and do not share it with anyone.</p>
            <hr>
            <small style="color:gray;">This is an automated email from campusfee System.</small>
          </body>
        </html>
        """

        # Attach both versions
        # msg.attach(MIMEText(text, "plain"))
        msg.attach(MIMEText(html, "html"))

        # Send email
        server.send_message(msg)
        print("✅ Email sent successfully!")

        # Close connection
        server.quit()
        return HttpResponse("<script>window.location='/otp'</script>")
    else:
        return HttpResponse("<script>alert('Email not found');window.location='/forgotpassword'</script>")


def otp(request):
    return render(request,"otp.html")
def otpbuttonclick(request):
    otp  = request.POST["textfield"]
    if otp == str(request.session['otp']):
        return HttpResponse("<script>window.location='/forgotpswdpswed'</script>")
    else:
        return HttpResponse("<script>alert('incorrect otp');window.location='/otp'</script>")

def forgotpswdpswed(request):
    return render(request,"forgotpswdpswed.html")
def forgotpswdpswedbuttonclick(request):
    np = request.POST["password"]
    User.objects.filter(username=request.session['email']).update(password=make_password(np))
    return HttpResponse("<script>alert('password has been changed');window.location='/' </script>")


#------flutter


def forgotemail(request):
    import random
    import smtplib
    email = request.POST['email']
    print(email)
    data = User.objects.filter(username=email)
    print(data)
    if data.exists():
        otp = str(random.randint(100000, 999999))
        print(otp)
        # *✨ Python Email Codeimport smtplib*

        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart

        # ✅ Gmail credentials (use App Password, not real password)
        try:
            sender_email = "campusfee@gmail.com"
            receiver_email = email  # change to actual recipient
            app_password = "ccfi kibf kyhf ipqa"
            # Setup SMTP
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, app_password)

            # Create the email
            msg = MIMEMultipart("alternative")
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = "🔑 Forgot Password "

            # Plain text (backup)
            # text = f"""
            # Hello,

            # Your password for Smart Donation Website is: {pwd}

            # Please keep it safe and do not share it with anyone.
            # """

            # HTML (attractive)
            html = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport" content="width=device-width, initial-scale=1.0">
                    <title>Password Reset OTP</title>
                </head>
                <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                            line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">

                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                        <h1 style="color: white; margin: 0; font-size: 28px;">
                            🔐 Smart Donation
                        </h1>
                    </div>

                    <div style="background-color: #f9f9f9; padding: 40px 30px; border-radius: 0 0 10px 10px; 
                                border: 1px solid #eaeaea;">

                        <h2 style="color: #2d3748; margin-top: 0;">Password Reset Request</h2>

                        <p style="color: #4a5568; font-size: 16px;">
                            Hello,
                        </p>

                        <p style="color: #4a5568; font-size: 16px;">
                            You requested to reset your password. Use the OTP below to proceed:
                        </p>

                        <div style="background: white; border-radius: 8px; padding: 20px; 
                                    text-align: center; margin: 30px 0; border: 2px dashed #cbd5e0;">
                            <div style="font-size: 32px; font-weight: bold; letter-spacing: 10px; 
                                        color: #2c7be5; margin: 10px 0;">
                                {otp}
                            </div>
                            <div style="font-size: 14px; color: #718096; margin-top: 10px;">
                                (Valid for 10 minutes)
                            </div>
                        </div>

                        <p style="color: #4a5568; font-size: 16px;">
                            Enter this code on the password reset page to complete the process.
                        </p>

                        <div style="background-color: #fef3c7; border-left: 4px solid #d97706; 
                                    padding: 15px; margin: 25px 0; border-radius: 4px;">
                            <p style="color: #92400e; margin: 0; font-size: 14px;">
                                ⚠️ <strong>Security tip:</strong> Never share this OTP with anyone. 
                                Our team will never ask for your password or OTP.
                            </p>
                        </div>

                        <p style="color: #718096; font-size: 14px;">
                            If you didn't request this password reset, please ignore this email or 
                            contact our support team if you have concerns.
                        </p>

                        <hr style="border: none; border-top: 1px solid #e2e8f0; margin: 30px 0;">

                        <p style="text-align: center; color: #a0aec0; font-size: 12px;">
                            This is an automated email from Smart Donation System.<br>
                            © {datetime.datetime.now().year} Smart Donation. All rights reserved.
                        </p>

                    </div>
                </body>
                </html>
                """

            # Attach both versions
            # msg.attach(MIMEText(text, "plain"))
            msg.attach(MIMEText(html, "html"))

            # Send email
            server.send_message(msg)
            print("✅ Email sent successfully!", otp)

            # Close connection
            server.quit()

        except Exception as e:
            print("❌ Error loading email credentials:", e)
            return JsonResponse({'status': "ok", 'otpp': otp})

        return JsonResponse({'status': 'ok', 'otpp': otp})
    return JsonResponse({'status': "not found"})


def forgotpass(request):
    email = request.POST['email']
    npass = request.POST['password']
    cpass = request.POST['confirmpassword']
    print(email, npass, cpass)
    if npass == cpass:
        User.objects.filter(username=email).update(password=make_password(npass))
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'invalid'})



def view_bus_pass(request):
    sid=request.POST['sid']
    print(sid,"SID")
    data=bus_pass.objects.filter(STUDENT_id=sid).order_by("-id")
    print(data)
    message=[]
    for i in data:
        #   return only last bus pass
        message.append({
            "id":i.id,
            "name":i.STUDENT.name,
            "admission_no":i.STUDENT.admission_no,
            "bus_number":i.BUS.bus_number,
            "start_point":i.BUS_ROUTE.start_point,
            "end_point":i.BUS_ROUTE.end_point,
            "fee":i.BUS_ROUTE.fee,
            "issue_date":i.issue_date,
            "expiry_date":i.expiry_date,
        })
        print(message)
        return JsonResponse({'status': 'ok', 'data': message})
    return JsonResponse({'status': 'ok', 'data': []})


def student_view_notification(request):
    data=notification.objects.all().order_by("-id")
    message = []
    for i in data:
        message.append({
            "id": i.id,
            "title": i.title,
            "description": i.description,
            "date": i.date,
        })
        print(message)
    return JsonResponse({'status': 'ok', 'data': message})

def notification_backend(request):
    sid=request.POST['user_id']
    dt=request.POST['dt']
    print(dt, datetime.datetime.now().strftime("%Y-%m-%d"))
    if dt!=datetime.datetime.now().strftime("%Y-%m-%d"):
        dt=datetime.datetime.now().strftime("%Y-%m-%d")

    stud_obj=student.objects.get(id=sid)
    txt = ""
    noti=notification.objects.filter(date=datetime.datetime.now().date()).order_by("-id")
    for i in noti:
        txt += "You have a general notification"+" "+ str(i.title)+" " + str(i.description)

    noti=notification_college_bus_fee.objects.filter(BUS_id=stud_obj.BUS_id).order_by("-id")

    if noti.exists():
        noti=noti[0]
        bus_data=college_payment.objects.filter(type="bus fee", STUDENT_id=sid,
                    date__gte=noti.from_date, date__lte=noti.to_date)
        if bus_data.exists():
            pass
        else:
            txt+="Bus fee payment of " + str(noti.amount) + " pending. Last date for payment " \
                "without fine is " + str(noti.due_date) + " and with fine is "+str(noti.fine_due_date)

    crs_fee=notification_college_fee.objects.filter(COURSE_id=stud_obj.COURSE_id).order_by("-id")
    if crs_fee.exists():
        crs_fee=crs_fee[0]
        crs_data=college_payment.objects.filter(type="college fee", STUDENT_id=sid,
                    date__gte=crs_fee.from_date, date__lte=crs_fee.to_date)
        if crs_data.exists():
            pass
        else:
            txt+="\nCollege fee payment of " + str(crs_fee.amount) + " pending. Last date for payment " \
                "without fine is " + str(crs_fee.due_date) + " and with fine is "+str(crs_fee.fine_due_date)
    return JsonResponse({"status":"ok", "txt":txt, "dt":dt})


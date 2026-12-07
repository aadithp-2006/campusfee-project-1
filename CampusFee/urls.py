"""CampusFee URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.loginn),
    path('login_home',views.login_home),
    path('add_dept_post',views.add_dept_post),
    path('add_department',views.add_department),
    path('view_department',views.view_department),
    path('edit_department/<id>',views.edit_department),
    path('edit_dept_post/<id>',views.edit_dept_post),
    path('delete_department/<id>',views.delete_department),
    path('add_course/<id>',views.add_course),
    path('add_course_post/<id>',views.add_course_post),
    path('view_course',views.view_course),
    path('edit_course/<id>',views.edit_course),
    path('edit_course_post/<id>',views.edit_course_post),
    path('delete_course/<id>',views.delete_course),
    path('add_course_fee/<id>',views.add_course_fee),
    path('add_course_fee_post/<id>',views.add_course_fee_post),
    path('view_course_fee',views.view_course_fee),
    path('edit_course_fee/<id>',views.edit_course_fee),
    path('edit_course_fee_post/<id>',views.edit_course_fee_post),
    path('delete_course_fee/<id>',views.delete_course_fee),
    path('admin_home',views.admin_home),
    path('add_bus',views.add_bus),
    path('add_bus_post',views.add_bus_post),
    path('view_bus',views.view_bus),
    path('edit_bus/<id>',views.edit_bus),
    path('edit_bus_post/<id>',views.edit_bus_post),
    path('delete_bus/<id>',views.delete_bus),
    path('add_bus_route/<id>',views.add_bus_route),
    path('add_bus_route_post/<id>',views.add_bus_route_post),
    path('view_bus_route',views.view_bus_route),
    path('edit_bus_route/<id>',views.edit_bus_route),
    path('edit_bus_route_post/<id>',views.edit_bus_route_post),
    path('delete_bus_route/<id>',views. delete_bus_route),
    path('add_student',views.add_student),
    path('add_student_post',views.add_student_post),
    path('change_password_admin',views.change_password_admin),
    path('change_password_admin_post',views.change_password_admin_post),

    path('edit_student/<id>',views.edit_student),
    path('edit_student_post/<id>',views.edit_student_post),
    path('view_student',views.view_student),
    path('delete_student/<id>', views.delete_student),
    path('add_parent/<id>',views.add_parent),
    path('add_parent_post/<id>',views.add_parent_post),
    path('view_parent',views.view_parent),
    path('edit_parent/<id>',views.edit_parent),
    path('edit_parent_post/<id>',views.edit_parent_post),
    path('delete_parent/<id>', views.delete_parent),
    path('add_notification_college_fee/<id>',views.add_notification_college_fee),
    path('add_notification_college_fee_post/<id>',views.add_notification_college_fee_post),
    path('delete_notification_college_fee/<id>',views.delete_notification_college_fee),
    path('view_notification_college_fee_admin',views.view_notification_college_fee_admin),
    path('add_notification_college_bus_fee/<id>',views.add_notification_college_bus_fee),
    path('add_notification_college_bus_fee_post/<id>',views.add_notification_college_bus_fee_post),
    path('view_notification_college_bus_fee_admin', views.view_notification_college_bus_fee_admin),
    path('edit_notification_college_fee/<id>',views.edit_notification_college_fee),
    path('edit_notification_college_fee_post/<id>',views.edit_notification_college_fee_post),
    path('delete_notification_college_bus_fee/<id>',views.delete_notification_college_bus_fee),
    path('edit_notification_college_bus_fee/<id>',views.edit_notification_college_bus_fee),
    path('edit_notification_college_bus_fee_post/<id>',views.edit_notification_college_bus_fee_post),
    path('view_bus_payment',views.view_bus_payment),
    path('view_college_payment',views.view_college_payment),
    path('view_pending_college_fees', views.view_pending_college_fees),

    path('view_pending_course_fee',views.view_pending_course_fee),
    path('view_pending_course_fee_post',views.view_pending_course_fee_post),
    path('view_pending_bus_fee',views.view_pending_bus_fee),
    path('view_pending_bus_fee_post',views.view_pending_bus_fee_post),
    path('view_complaint',views.view_complaint),
    path('send_reply/<id>',views.send_reply),
    path('send_reply_post/<id>',views.send_reply_post),
    path('add_digital_notice_board',views.add_digital_notice_board),
    path('add_digital_notice_board_post',views.add_digital_notice_board_post),
    path('view_digital_notice_board',views.view_digital_notice_board),
    path('edit_digital_notice_board/<id>',views.edit_digital_notice_board),
    path('edit_digital_notice_board_post/<id>',views.edit_digital_notice_board_post),
    path('delete_digital_notice_board/<id>',views.delete_digital_notice_board),
    path('view_allcated_bus',views.view_allcated_bus),
    path('view_bus_notice_board',views.view_bus_notice_board),
    path('student_course_fees',views.student_course_fees),
    path('view_student_bus',views.view_student_bus),
    path('view_notification_college_fee',views.view_notification_college_fee),
    path('view_notification_college_bus_fee',views.view_notification_college_bus_fee),
    path('view_reply',views.view_reply),
    path('loginnn',views.loginnn),
    path('send_complaint',views.send_complaint),
    path('change_password_student',views.change_password_student),
    path('view_notice_board',views.view_notice_board),
    path('change_password_bus',views.change_password_bus),
    path('view_college_payment_historyy',views.view_college_payment_historyy),
    path('view_bus_payment_history',views.view_bus_payment_history),
    path('chatt/<u>',views.chatt),
    path('chatsnd/<u>',views.chatsnd),
    path('chatrply',views.chatrply),
    path('user_sendchat',views.user_sendchat),
    path('user_viewchat',views.user_viewchat),
    path('college_fee_payment',views.college_fee_payment),
    path('college_bus_fee_payment',views.college_bus_fee_payment),
    path('viewmorepayment',views.viewmorepayment),

    path('forgotpassword', views.forgotpassword),
    path('forgotpasswordbuttonclick', views.forgotpasswordbuttonclick),
    path('otp', views.otp),
    path('otpbuttonclick', views.otpbuttonclick),
    path('forgotpswdpswed', views.forgotpswdpswed),
    path('forgotpswdpswedbuttonclick', views.forgotpswdpswedbuttonclick),

    path('updatelocation', views.updatelocation),   #   bus
    path('view_bus_pass',views.view_bus_pass),
    path('view_bus',views.view_bus),
    path('update_bus_status',views.update_bus_status),

    path('student_view_notification',views.student_view_notification),
    path('notification_backend',views.notification_backend),
    path('view_notification_college_fee_new',views.view_notification_college_fee_new),
    path('update_bus_loc',views.update_bus_loc),
    path('add_general_notification',views.add_general_notification),
    path('add_general_notification_post',views.add_general_notification_post),
    path('view_general_notification',views.view_general_notification),
    path('forgotemail',views.forgotemail),
    path('forgotpass',views.forgotpass),
    path('logouts',views.logouts),
    path('deletegene/<id>',views.deletegene),
    path('update_sem',views.update_sem),
    path('update_sem_post',views.update_sem_post),
]

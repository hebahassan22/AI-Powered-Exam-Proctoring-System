from datetime import datetime

from django.contrib.auth import login, authenticate
from django.contrib.auth.hashers import make_password
from django.core.checks import messages
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import Group


# Create your views here.
from .models import *


def logins(request):

    return render(request,'loginpage.html')


def login_post(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.groups.filter(name="admin").exists():
                login(request, user)
                return redirect("/myapp/adminhome/")
            else:
                messages.Warning(request, "Invalid username or password")
                return redirect('/myapp/logins/')
        else:
            messages.Warning(request, "Invalid username or password")
            return redirect('/myapp/logins/')

    return render(request, "loginpage.html")



def logout(request):
    return render(request, "loginpage.html")


def adminhome(request):
    wc = Staff_table.objects.count()
    uc = Student_table.objects.count()
    pc = Exam_table.objects.count()
    hc = Hall_table.objects.count()
    exams = Exam_table.objects.all()
    seating = Seating_table.objects.all()

    return render(request, 'hod/index.html', {
        'wc': wc,
        'uc': uc,
        'pc': pc,
        'hc': hc,
        'data': exams,
        'seating': seating,
    })



def admin_add_staff(request):
    ab=Department_table.objects.all()
    return render(request,'hod/add staff.html',{'data':ab})


def admin_add_staff_post(request):
    DEPARTMENT = request.POST['DEPARTMENT']
    staffname = request.POST['name']
    staffemail = request.POST['email']
    staffphone = request.POST['phone']
    staffpin = request.POST['pin']
    qualification = request.POST['qualification']
    experience = request.POST['experience']

    place = request.POST['place']
    photo = request.FILES['photo']
    district = request.POST['district']
    state = request.POST['state']
    username = request.POST['username']
    password = request.POST['password']

    fs=FileSystemStorage()
    path=fs.save(photo.name,photo)


    log=User.objects.create(username=username,password=make_password(password),email=staffemail,first_name=staffname)
    log.save()

    log.groups.add(Group.objects.get(name='staff'))


    obj = Staff_table()
    obj.DEPARTMENT = Department_table.objects.get(id=DEPARTMENT)
    obj.staffname = staffname
    obj.staffemail = staffemail
    obj.staffphone = staffphone
    obj.staffpin = staffpin
    obj.qualification = qualification
    obj.experience = experience
    obj.place = place
    obj.photo = path
    obj.district = district
    obj.state = state
    obj.LOGIN = log
    obj.save()
    return redirect('/myapp/admin_view_staff/')


def admin_view_staff(request):
    a=Staff_table.objects.all()
    return render(request,'hod/view staff.html',{'data':a})





def admin_delete_staff(request,id):
    a=Staff_table.objects.get(id=id)
    User.objects.get(id=a.LOGIN.id).delete()
    return redirect('/myapp/admin_view_staff/')

def admin_edit_staff(request,id):
    a=Staff_table.objects.get(id=id)
    ab=Department_table.objects.all()
    request.session['stid']=id
    return render(request,'hod/edit staff.html',{'data':a,'dept':ab})

def admin_edit_staff_post(request):
    DEPARTMENT = request.POST['DEPARTMENT']
    staffname = request.POST['name']
    staffemail = request.POST['email']
    staffphone = request.POST['phone']
    staffpin = request.POST['pin']
    qualification = request.POST['qualification']
    experience = request.POST['experience']

    place = request.POST['place']
    # photo = request.FILES['photo']
    district = request.POST['district']
    state = request.POST['state']

    obj = Staff_table.objects.get(id=request.session['stid'])

    if 'photo' in request.FILES:
        photo = request.FILES['photo']

        obj.photo = photo
        obj.save()

    obj.DEPARTMENT = Department_table.objects.get(id=DEPARTMENT)
    obj.staffname = staffname
    obj.staffemail = staffemail
    obj.staffphone = staffphone
    obj.staffpin = staffpin
    obj.qualification = qualification
    obj.experience = experience
    obj.place = place
    obj.district = district
    obj.state = state
    obj.save()
    return redirect('/myapp/admin_view_staff/')


def admin_add_department(request):
    return render(request,'hod/add_department.html')

def admin_view_department(request):
    a=Department_table.objects.all()
    return render(request,'hod/view_department.html',{'data':a})


def admin_add_subject(request):
    return render(request,'hod/add subject.html')

def admin_add_subject_post(request):
    COURSE=request.session['cid']
    subject=request.POST['subject']
    sem=request.POST['sem']
    obj=Subject_table()
    obj.subject=subject
    obj.sem=sem
    obj.COURSE = Course_table.objects.get(id=COURSE)
    obj.save()
    return redirect(f'/myapp/admin_view_subject/{COURSE}')


def admin_view_subject(request,id):
    request.session['cid']=id
    a=Subject_table.objects.filter(COURSE_id=id)
    return render(request,'hod/view subject.html',{'data':a})

def admin_delete_subject(request,id):
    a=Subject_table.objects.get(id=id)
    a.delete()
    id=request.session['cid']
    return redirect(f'/myapp/admin_view_subject/{id}')

def admin_edit_subject(request,id):
    a=Subject_table.objects.get(id=id)
    # cors = Course_table.objects.all()
    request.session['subid']=id
    return render(request,'hod/edit subject.html',{'info':a})

def admin_edit_subject_post(request):
    subject = request.POST['subject']
    COURSE = request.session['cid']
    sem = request.POST['sem']
    obj = Subject_table.objects.get(id=request.session['subid'])
    obj.subject = subject
    obj.sem = sem
    obj.course = Course_table.objects.get(id=COURSE)
    obj.save()
    return redirect(f'/myapp/admin_view_subject/{COURSE}')


def admin_add_course(request):
    dept=Department_table.objects.all()
    return render(request,'hod/add course.html',{'data':dept})

def admin_add_course_post(request):
    coursename=request.POST['course']
    dept=request.POST['dept']
    sem=request.POST['sem']

    cc=Course_table()
    cc.DEPARTMENT=Department_table.objects.get(id=dept)
    cc.coursename=coursename
    cc.sem=sem
    cc.save()
    return redirect('/myapp/admin_view_course/')

def admin_view_course(request):
    a=Course_table.objects.all()
    return render(request,'hod/view course.html',{'data':a})

def admin_delete_course(request,id):
    a=Course_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_course/')

def admin_edit_course(request,id):
    request.session['cid']=id
    dept=Department_table.objects.all()
    course=Course_table.objects.get(id=id)
    return render(request,'hod/edit course.html',{'data':dept,'cors':course})

def admin_edit_course_post(request):
    coursename = request.POST['course']
    dept = request.POST['dept']
    sem = request.POST['sem']

    cc = Course_table.objects.get(id=request.session['cid'])
    cc.department = Department_table.objects.get(id=dept)
    cc.coursename = coursename
    cc.sem = sem
    cc.save()
    return redirect('/myapp/admin_view_course/')


def admin_add_assign(request):
    staff=Staff_table.objects.all()
    return render(request,'hod/assign subjects.html',{'data':staff})

def admin_add_assign_post(request):
    sub=request.session['sid']
    staff=request.POST['staff']

    obj=Assign_table()
    obj.STAFF=Staff_table.objects.get(id=staff)
    obj.SUBJECT=Subject_table.objects.get(id=sub)
    obj.date=datetime.now().today()
    obj.save()
    return redirect(f'/myapp/admin_view_assign/{sub}')


def admin_edit_assign(request,id):
    staff=Staff_table.objects.all()
    a = Assign_table.objects.get(id=id)
    request.session['aid'] = id
    return render(request,'hod/edit assign sub.html',{'data':staff,'val':a})

def admin_edit_assign_post(request):
    sub=request.session['sid']
    staff=request.POST['staff']

    obj = Assign_table.objects.get(id=request.session['aid'])
    obj.STAFF=Staff_table.objects.get(id=staff)
    obj.SUBJECT=Subject_table.objects.get(id=sub)
    obj.date=datetime.now().today()
    obj.save()
    return redirect(f'/myapp/admin_view_assign/{sub}')

def admin_view_assign(request,id):
    request.session['sid']=id
    a=Assign_table.objects.filter(SUBJECT_id=id)
    return render(request,'hod/view asssign sub.html',{'data':a})



def admin_delete_assign(request,id):
    a=Assign_table.objects.get(id=id)
    a.delete()
    id=request.session['sid']
    return redirect(f'/myapp/admin_view_assign/{id}')



def admin_add_department_post(request):
    deparment=request.POST['department']
    obj=Department_table()
    obj.department=deparment
    obj.save()

    return redirect('/myapp/admin_view_department/')

def admin_delete_department(request,id):
    a=Department_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_department/')


def admin_edit_department(request,id):
    request.session['did']=id
    ab=Department_table.objects.get(id=id)
    return render(request,'hod/edit_department.html',{'data':ab})

def admin_edit_department_post(request):
    deparment = request.POST['department']
    obj = Department_table.objects.get(id=request.session['did'])
    obj.department = deparment
    obj.save()
    return redirect('/myapp/admin_view_department/')



def admin_add_exam(request):
    return render(request, 'hod/add_exam.html')


def admin_add_exam_post(request):
    exam_name=request.POST['exam_name']
    exam_date=request.POST['exam_date']
    fromtime=request.POST['fromtime']
    totime=request.POST['totime']
    ab=Exam_table()
    ab.exam_name=exam_name
    ab.date=exam_date
    ab.fromtime=fromtime
    ab.totime=totime
    ab.save()
    return redirect('/myapp/admin_view_exam/')


def admin_view_exam(request):
    ab=Exam_table.objects.all()
    return render(request,'hod/view_exam.html',{'data':ab})


def edit_exam(request,id):
    request.session['id']=id
    ab=Exam_table.objects.get(id=id)
    return render(request,'hod/edit_exam.html',{'data':ab})

def edit_exampost(request):
    exam_name=request.POST['exam_name']
    fromtime=request.POST['fromtime']
    totime=request.POST['totime']
    ab=Exam_table.objects.get(id=request.session['id'])
    ab.exam_name=exam_name
    ab.fromtime=fromtime
    ab.totime=totime
    ab.save()
    return redirect('/myapp/admin_view_exam/')


def admin_view_notification(request,id):
    ob=notification.objects.filter(TT__EXAM__id=id)
    return render(request,'hod/view_noti.html',{"data":ob})


def add_hall(request):
    return render(request,'hod/add_hall.html')

def add_hall_post(request):
    room_number=request.POST['room_number']
    block=request.POST['block']
    totalcount=request.POST['totalcount']

    ab=Hall_table()
    ab.room_number=room_number
    ab.block=block
    ab.totalcount=totalcount
    ab.save()
    return redirect('/myapp/view_hall/')

def edit_hall(request,id):
    ob=Hall_table.objects.get(id=id)
    request.session['hid']=id
    return render(request,'hod/edit_hall.html',{'data':ob})

def edit_hall_post(request):
    room_number=request.POST['room_number']
    block=request.POST['block']
    totalcount=request.POST['totalcount']

    ab=Hall_table.objects.get(id=request.session['hid'])
    ab.room_number=room_number
    ab.block=block
    ab.totalcount=totalcount
    ab.save()
    return redirect('/myapp/view_hall/')


def view_hall(request):
    ab=Hall_table.objects.all()
    return render(request,'hod/view_hall.html',{'data':ab})


def delete_hall(request,id):
    ab=Hall_table.objects.get(id=id)
    ab.delete()
    return redirect('/myapp/view_hall/')

def delete_exam(request,id):
    ab=Exam_table.objects.get(id=id)
    ab.delete()
    return redirect('/myapp/admin_view_exam/')


def view_hallallocate(request,id):
    request.session['hid']=id
    ab = hall_allocation.objects.filter(HALL_NAME_id=id)

    return render(request,'hod/view_hallallocation.html',{'data':ab,})





def hall_allocate(request):
    TT = time_table.objects.all()
    Staff = Staff_table.objects.all()
    return render(request,'hod/allocate_hall.html',{'data':TT,'staff':Staff})



def hall_allocation_post(request):
    HALL_NAME=request.session['hid']
    TIMETABLE=request.POST['TIMETABLE']
    STAFF=request.POST['STAFF']
    ab=hall_allocation()
    ab.HALL_NAME=Hall_table.objects.get(id=HALL_NAME)
    ab.TIMETABLE=time_table.objects.get(id=TIMETABLE)
    ab.STAFF=Staff_table.objects.get(id=STAFF)
    ab.date=datetime.today()
    ab.save()
    return redirect(f'/myapp/view_hallallocate/{HALL_NAME}')



def delete_hallallocate(request,id):
    ab=hall_allocation.objects.get(id=id)
    ab.delete()
    id=request.session['hid']
    return redirect(f'/myapp/view_hallallocate/{id}')



def view_timetable(request):

    ab = time_table.objects.all()

    return render(request,'hod/view_timetable.html',{'data':ab,})





def add_timetable(request):
    ab = Exam_table.objects.all()
    bc = Subject_table.objects.all()
    return render(request, 'hod/add_timetable.html', {'data':ab, 'val':bc})



def add_timetable_post(request):
    EXAM=request.POST['exam']
    SUBJECT=request.POST['SUBJECT']
    start_time=request.POST['start_time']
    end_time=request.POST['end_time']
    ab=time_table()
    ab.EXAM=Exam_table.objects.get(id=EXAM)
    ab.SUBJECT=Subject_table.objects.get(id=SUBJECT)
    ab.start_time=start_time
    ab.date=datetime.now().today()
    ab.end_time=end_time
    ab.save()
    return redirect('/myapp/view_timetable/')




def edit_timetable(request,id):
    ab = Exam_table.objects.all()
    bc = Subject_table.objects.all()
    b=time_table.objects.get(id=id)
    request.session['tid']=id
    return render(request, 'hod/edit_timetable.html', {'data':ab, 'val':bc,'edata':b})



def edit_timetable_post(request):
    EXAM=request.POST['exam']
    SUBJECT=request.POST['SUBJECT']
    start_time=request.POST['start_time']
    end_time=request.POST['end_time']
    ab=time_table.objects.get(id=request.session['tid'])
    ab.EXAM=Exam_table.objects.get(id=EXAM)
    ab.SUBJECT=Subject_table.objects.get(id=SUBJECT)
    ab.start_time=start_time
    ab.date=datetime.now().today()
    ab.end_time=end_time
    ab.save()
    return redirect('/myapp/view_timetable/')



def admin_delete_timetable(request,id):
    a=time_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/view_timetable/')


def View_seating(request,id):
    request.session['tid']=id

    ab = Seating_table.objects.filter(TT_id=id)

    return render(request,'hod/view seating.html',{'data':ab})





def add_seating(request):
    HALL = Hall_table.objects.all()
    STUDENT = Student_table.objects.all()
    return render(request,'hod/add_seating.html',{'data':HALL,'val':STUDENT})



def add_seating_post(request):
    TT=request.session['tid']
    HALL=request.POST['HALL']
    STUDENT=request.POST['STUDENT']
    seat_number=request.POST['seat_number']
    ab=Seating_table()
    ab.HALL=Hall_table.objects.get(id=HALL)
    ab.TT=time_table.objects.get(id=TT)
    ab.STUDENT=Student_table.objects.get(id=STUDENT)
    ab.seat_number=seat_number
    ab.save()
    return redirect(f'/myapp/View_seating/{TT}')


def edit_seating(request,id):
    HALL = Hall_table.objects.all()
    STUDENT = Student_table.objects.all()
    seat = Seating_table.objects.get(id=id)
    request.session['sid']=id
    return render(request,'hod/edit_seating.html',{'data':HALL,'val':STUDENT,'seat':seat})



def edit_seating_post(request):
    TT=request.session['tid']
    HALL=request.POST['HALL']
    STUDENT=request.POST['STUDENT']
    seat_number=request.POST['seat_number']
    ab=Seating_table.objects.get(id=request.session['sid'])
    ab.HALL=Hall_table.objects.get(id=HALL)
    ab.TT=time_table.objects.get(id=TT)
    ab.STUDENT=Student_table.objects.get(id=STUDENT)
    ab.seat_number=seat_number
    ab.save()
    return redirect(f'/myapp/View_seating/{TT}')




def admin_delete_seating(request,id):
    a=Seating_table.objects.get(id=id)
    a.delete()
    a=request.session['tid']
    return redirect(f'/myapp/View_seating/{a}')



################33flutter################



# from django.http import JsonResponse
# from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)

            if user.groups.filter(name='student').exists():
                return JsonResponse({'task': 'valid','type': 'user','lid': user.id})

            elif user.groups.filter(name='staff').exists():
                return JsonResponse({'task': 'valid','type': 'staff','lid': user.id})

            else:
                return JsonResponse({'task': 'valid','type': 'unknown','lid': user.id })
        else:
            return JsonResponse({'task': 'invalid'})

    return JsonResponse({'task': 'invalid'})




from django.http import JsonResponse
from django.contrib.auth.models import User
from .models import Student_table, Course_table
import subprocess
def StudentRegistrationFlutter(request):

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pin = request.POST.get('pin')
        place = request.POST.get('place')
        district = request.POST.get('district')
        state = request.POST.get('state')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        course_id = request.POST.get('course')
        username = request.POST.get('username')
        password = request.POST.get('password')
        image = request.FILES.get('image')

        log = User.objects.create(username=username, password=make_password(password))
        log.save()

        log.groups.add(Group.objects.get(name='student'))

        obj = Student_table()
        obj.LOGIN = log
        obj.name = name
        obj.email = email
        obj.phone = phone
        obj.pin = pin
        obj.course = Course_table.objects.get(id=course_id)
        obj.place = place
        obj.district = district
        obj.state = state
        obj.gender = gender
        obj.dob = dob
        obj.image = image
        obj.save()
        image_path = obj.image.path
        student_id = str(obj.id)

        subprocess.run([
            r"C:\Users\shrey\AppData\Local\Programs\Python\Python36\python.exe",
            r"C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\myapp\enf.py",
            student_id,
            image_path
        ]
        )


        return JsonResponse({'status': 'ok'})





def user_view_subject(request):
    l = []
    lid=request.POST['lid']
    ob=Student_table.objects.get(LOGIN__id=lid)
    ab=Subject_table.objects.filter(COURSE__id=ob.course.id)

    for i in ab:
        l.append({
            'id':i.id,
            'COURSE':i.COURSE.coursename,
            'subject':i.subject,
            'sem':i.sem,
        })

    return JsonResponse({"status":"ok","data":l})

def user_view_course(request):
    l = []
    ab=Course_table.objects.all()

    for i in ab:
        l.append({
            'id':i.id,
            'DEPARTMENT':i.DEPARTMENT.department,
            'coursename':i.coursename,
            'sem':i.sem,
        })

    return JsonResponse({"status":"ok","data":l})


#
#

def sendcomplaint(request):
    user_id=request.POST['lid']
    complaints=request.POST['complaint']

    obj=Complaints_table()
    obj.STUDENT=Student_table.objects.get(LOGIN_id=user_id)
    obj.complaint=complaints
    obj.date=datetime.today()
    obj.reply="pending"

    obj.save()

    return JsonResponse({'status':'ok'})


def viewcomplaint(request):
    user_id=request.POST['lid']
    l=[]
    ab=Complaints_table.objects.filter(STUDENT__LOGIN_id=user_id)
    for i in ab:
        l.append({
            'id':str(id),
            'complaint':str(i.complaint),
            'replay':str(i.reply),
            'date':str(i.date),

        })

    return JsonResponse({'status':'ok','data':l})



def send_feedback(request):
    lid=request.POST['lid']
    feedback=request.POST['feedback']
    rating=request.POST['rating']


    ob=Feedback_table()
    ob.student=Student_table.objects.get(LOGIN_id=lid)
    ob.feedback=feedback
    ob.rating=rating
    ob.date=datetime.now().today()
    ob.save()
    return JsonResponse({'status': 'ok'})


def Viewfeedback(request):
    user_id=request.POST['lid']
    l=[]
    ab=Feedback_table.objects.filter(student__LOGIN_id=user_id)
    for i in ab:
        l.append({
            'id':str(id),
            # 'USER':str(i.USER.name),
            'feedback':str(i.feedback),
            'rating':int(float(i.rating)),
            'date':str(i.date),

        })
    return JsonResponse({'status':'ok','data':l})



from django.http import JsonResponse
from .models import Exam_table, time_table, Subject_table, Seating_table, Hall_table
from .models import *
# def user_view_exam_full(request):
#     exams = Exam_table.objects.all()
#     result = []
#
#     for exam in exams:
#         # Get all time_table entries for this exam
#         timeslots = time_table.objects.filter(EXAM=exam)
#         timeslot_list = []
#
#         for ts in timeslots:
#             subjects = ts.SUBJECT
#             # Get all seating for this timeslot if needed
#             seats = Seating_table.objects.filter(TT=ts)
#             seat_list = []
#             for seat in seats:
#                 seat_list.append({
#                     "student": seat.STUDENT.name,
#                     "seat_number": seat.seat_number,
#                     "hall": f"{seat.HALL.block}-{seat.HALL.room_number}",
#                 })
#
#             timeslot_list.append({
#                 "subject": subjects.subject,
#                 "course": subjects.COURSE.coursename,
#                 "semester": subjects.sem,
#                 "start_time": ts.start_time.strftime("%H:%M") if ts.start_time else "",
#                 "end_time": ts.end_time.strftime("%H:%M") if ts.end_time else "",
#                 "date": ts.date.strftime("%d-%m-%Y") if ts.date else "",
#                 "seating": seat_list
#             })
#
#         result.append({
#             "exam_id": exam.id,
#             "exam_name": exam.exam_name,
#             "exam_date": exam.date.strftime("%d-%m-%Y") if exam.date else "",
#             "from_time": exam.fromtime.strftime("%H:%M") if exam.fromtime else "",
#             "to_time": exam.totime.strftime("%H:%M") if exam.totime else "",
#             "timeslots": timeslot_list
#         })
#
#     return JsonResponse({"status": "ok", "data": result})



















#
#
# def viewAssign(request):
#     l = []
#     ab=Assign_table.objects.all()
#
#     for i in ab:
#         l.append({
#             'id':i.id,
#             'STAFF':i.STAFF.staffname,
#             'SUBJECT':i.SUBJECT.subject,
#             'date':i.date,
#
#         })
#
#     return JsonResponse({"status":"ok","data":l})
#
#

def user_viewexam(request):
    l = []
    ab=Exam_table.objects.all()

    for i in ab:
        l.append({
            'id':i.id,
            'exam_name':i.exam_name,
            'date':i.date,
            'fromtime':i.fromtime,
            'totime':i.totime,

        })

    return JsonResponse({"status":"ok","data":l})


def user_view_seating(request):
    l = []
    ab=Seating_table.objects.all()

    for i in ab:
        l.append({
            'id':i.id,
            'TT':i.TT.EXAM.exam_name,
            'date':i.date,
            'fromtime':i.fromtime,
            'totime':i.totime,

        })

    return JsonResponse({"status":"ok","data":l})


#
# def viewtimetable(request):
#     l = []
#     ab=time_table.objects.all()
#
#     for i in ab:
#         l.append({
#             'id':i.id,
#             'EXAM':i.EXAM.exam_name,
#             'SUBJECT':i.SUBJECT.subject,
#             'start_time':i.start_time,
#             'end_time':i.end_time,
#             'totime':i.totime,
#             'date':i.date,
#
#         })
#
#     return JsonResponse({"status":"ok","data":l})
#
# def viewhall(request):
#     l = []
#     ab=Hall_table.objects.all()
#
#     for i in ab:
#         l.append({
#             'id':i.id,
#             'room_number':i.room_number,
#             'block':i.block,
#             'totalcount':i.totalcount,
#
#
#         })
#
#     return JsonResponse({"status":"ok","data":l})
#
#
# def viewhallalocation(request):
#     l = []
#     ab=Hall_table.objects.all()
#
#     for i in ab:
#         l.append({
#             'id':i.id,
#             'HALL_NAME':i.HALL_NAME.hall_name,
#             'TIMETABLE':i.TIMETABLE,
#             'STAFF':i.STAFF
#
#
#         })
#
#     return JsonResponse({"status":"ok","data":l})
#
#



def user_view_exam_full(request):
    result = []
    exams = Exam_table.objects.all()

    for exam in exams:
        timeslot_list = []

        timeslots = time_table.objects.filter(EXAM=exam)
        for ts in timeslots:
            seat_list = []

            seats = Seating_table.objects.filter(TT=ts)
            for seat in seats:
                seat_list.append({
                    "student": seat.STUDENT.name,
                    "seat_number": seat.seat_number,
                    "hall": f"{seat.HALL.block}-{seat.HALL.room_number}"
                })

            timeslot_list.append({
                "subject": ts.SUBJECT.subject,
                "course": ts.SUBJECT.COURSE.coursename,
                "semester": ts.SUBJECT.sem,
                "start_time": (ts.start_time),
                "end_time": (ts.end_time),
                "date": (ts.date),
                "seating": seat_list
            })

        result.append({
            "exam_id": exam.id,
            "exam_name": exam.exam_name,
            "exam_date": (exam.date),
            "from_time": (exam.fromtime),
            "to_time": (exam.totime),
            "timeslots": timeslot_list
        })

    return JsonResponse({"status": "ok", "data": result})




####################STAFF####################

def staffViewfeedback(request):
    l=[]
    ab=Feedback_table.objects.all()
    for i in ab:
        l.append({
            'id':str(id),
            'student':str(i.student.name),
            'feedback':str(i.feedback),
            'rating':int(float(i.rating)),
            'date':str(i.date),

        })
    return JsonResponse({'status':'ok','data':l})

from django.http import JsonResponse
from .models import Assign_table

# def staff_view_assignsubject(request):
#     lid = request.POST.get('lid')  # staff login id
#
#     if not lid:
#         return JsonResponse({'status': 'error', 'message': 'Missing lid'})
#
#     data = []
#
#     assignments = Assign_table.objects.filter(
#         STAFF__LOGIN_id=lid
#     ).select_related('SUBJECT')
#
#     for i in assignments:
#         data.append({
#             'id': str(i.id),
#             'SUBJECT': i.SUBJECT.subject,
#             'date': str(i.date),
#         })
#
#     return JsonResponse({'status': 'ok', 'data': data})


def staff_view_assignsubject(request):
    lid=request.POST['lid']
    data = []
    assignments = Assign_table.objects.filter(STAFF__LOGIN=lid).select_related('SUBJECT')
    for i in assignments:
        data.append({
            'id': str(i.id),
            'SUBJECT': i.SUBJECT.subject,
            'date': str(i.date),
        })
    print(data)
    return JsonResponse({'status': 'ok', 'data': data})







def staff_view_exam(request):

    l=[]
    ab=Exam_table.objects.all()
    for i in ab:
        l.append({
            'id':str(i.id),
            'exam_name':str(i.exam_name),
            'date':str(i.date),
            'fromtime':str(i.fromtime),
            'totime':str(i.totime),


        })
    return JsonResponse({'status':'ok','data':l})



def staff_view_halls(request):

    l=[]
    ab=Hall_table.objects.all()
    for i in ab:
        l.append({
            'id':str(i.id),
            'room_number':str(i.room_number),
            'block':str(i.block),
            'totalcount':str(i.totalcount),
        })
    return JsonResponse({'status':'ok','data':l})




#
# def staff_Allocatedhall(request):
#
#     l=[]
#     ab=hall_allocation.objects.all()
#     for i in ab:
#         l.append({
#             'id':str(i.id),
#             'HALL_NAME':str(i.HALL_NAME.room_number),
#             'TIMETABLE':str(i.TIMETABLE.start_time),
#             'date':str(i.date),
#
#
#
#         })
#     return JsonResponse({'status':'ok','data':l})


from django.http import JsonResponse
#
# def staff_Allocatedhall(request):
#
#     allocations = hall_allocation.objects.select_related(
#         'HALL_NAME', 'TIMETABLE', 'TIMETABLE__EXAM', 'TIMETABLE__SUBJECT'
#     )
#
#     data = []
#     for a in allocations:
#         data.append({
#             'id': str(a.id),
#             'room_number': str(a.HALL_NAME.room_number),
#             'block': str(a.HALL_NAME.block),
#             'exam': str(a.TIMETABLE.EXAM.exam_name),
#             'subject': str(a.TIMETABLE.SUBJECT.subject),
#             'start_time': a.TIMETABLE.start_time.strftime("%H:%M") if a.TIMETABLE.start_time else "",
#             'end_time': a.TIMETABLE.end_time.strftime("%H:%M") if a.TIMETABLE.end_time else "",
#             'date': str(a.date),
#         })
#
#     return JsonResponse({'status': 'ok', 'data': data})



def staff_Allocatedhall(request):
    lid = request.POST.get('lid')

    if not lid:
        return JsonResponse({'status': 'error', 'message': 'lid missing'})

    allocations = hall_allocation.objects.filter(
        STAFF__LOGIN__id=lid
    ).select_related(
        'HALL_NAME', 'TIMETABLE', 'TIMETABLE__EXAM', 'TIMETABLE__SUBJECT'
    )

    data = []
    for a in allocations:
        data.append({
            'id': a.id,
            'room_number': a.HALL_NAME.room_number,
            'block': a.HALL_NAME.block,
            'exam': a.TIMETABLE.EXAM.exam_name,
            'subject': a.TIMETABLE.SUBJECT.subject,
            'start_time': a.TIMETABLE.start_time.strftime("%H:%M") if a.TIMETABLE.start_time else "",
            'end_time': a.TIMETABLE.end_time.strftime("%H:%M") if a.TIMETABLE.end_time else "",
            'date': str(a.date),
        })

    return JsonResponse({'status': 'ok', 'data': data})



def user_view_profile(request):
    lid = request.POST['lid']
    user = Student_table.objects.get(LOGIN_id=lid)

    return JsonResponse({
        'status': "ok",
        'name': user.name,
        'email': user.email,
        'phone': str(user.phone),
        'pin': str(user.pin),
        'place': user.place,
        'district': user.district,
        'state': user.state,
        'gender': user.gender,
        'dob': user.dob,
        'course': user.course.coursename,
        'image': user.image.url if user.image else ""
    })



def user_update_profile(request):
    lid = request.POST['lid']
    ob = Student_table.objects.get(LOGIN_id=lid)

    ob.name = request.POST['name']
    ob.email = request.POST['email']
    ob.phone = request.POST['phone']
    ob.pin = request.POST['pin']
    ob.place = request.POST['place']
    ob.district = request.POST['district']
    ob.state = request.POST['state']
    ob.gender = request.POST['gender']
    ob.dob = request.POST['dob']

    if 'image' in request.FILES:
        ob.image = request.FILES['image']


    ob.save()

    return JsonResponse({'status': 'ok'})


def add_notes(request):
    lid = request.POST['lid']
    subject_id = request.POST['subject_id']
    title = request.POST['title']
    file = request.FILES['file']
    print(request.POST)
    oba=Assign_table.objects.get(id=subject_id)

    ob = note_table()
    ob.subject = Subject_table.objects.get(id=oba.SUBJECT.id)
    ob.STAFF = Staff_table.objects.get(LOGIN__id=lid)
    ob.file = file
    ob.title = title
    ob.date = datetime.now()
    ob.save()

    return JsonResponse({'status': 'ok'})


def ViewNotes(request):
    subject_id = request.POST['subject_id']
    oba = Assign_table.objects.get(id=subject_id)
    ob = note_table.objects.filter(subject__id=oba.SUBJECT.id)

    mdata = []
    for i in ob:
        mdata.append({
            'id': i.id,
            'title': i.title,
            'note': i.file.url,
            'date': i.date.strftime('%Y-%m-%d'),
        })

    return JsonResponse({'status': 'ok', 'data': mdata})


def DeleteNotes(request):
    nid = request.POST['nid']
    note_table.objects.get(id=nid).delete()
    return JsonResponse({'status': 'ok'})


def ViewStudents(request):
    lid=request.POST['lid']
    staff=Staff_table.objects.get(LOGIN__id=lid)
    dep=staff.DEPARTMENT.id
    ob=Student_table.objects.filter(course__DEPARTMENT__id=dep)
    mdata=[]
    for i in ob:
        data={
            'id': i.id,
            'name': i.name,
            'email': i.email,
            'phone': str(i.phone),
            'place': i.place,
            'dob': str(i.dob),
            'image': i.image.url if i.image else "",
            'status': i.status,
            'logid': i.LOGIN.id,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})

def VerifyStudents(request):
    sid=request.POST['sid']
    ob=Student_table.objects.get(id=sid)
    ob.status=request.POST['status']
    ob.save()
    return JsonResponse({'status': 'ok'})



######################################chat###################


def User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    print((FROM_id,TOID_id))
    msg=request.POST['message']

    from  datetime import datetime
    c=ChatTable()
    c.sender_id=FROM_id
    c.receiver_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def User_viewchat(request):
    fromid = request.POST['from_id']
    toid = request.POST['to_id']
    # lmid = request.POST["lastmsgid"]
    from django.db.models import Q

    res = ChatTable.objects.filter(Q(sender_id=fromid, receiver_id=toid) | Q(sender_id=toid, receiver_id=fromid)).order_by('id')
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.sender_id, "date": i.date, "to": i.receiver_id})

    return JsonResponse({"status":"ok",'data':l})


def StudentViewStafff(request):
    lid=request.POST['lid']
    student=Student_table.objects.get(LOGIN__id=lid)
    dep=student.course.DEPARTMENT.id
    ob=Staff_table.objects.filter(DEPARTMENT__id=dep)
    mdata = []
    for i in ob:
        data={
            'id':i.id,
            'name':i.staffname,
            'email':i.staffemail,
            'phone':str(i.staffphone),
            'photo':i.photo.url,
            'logid':i.LOGIN.id,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


def StaffProfile(request):
    lid=request.POST['lid']
    staff=Staff_table.objects.get(LOGIN__id=lid)
    data={
        'name':staff.staffname,
        'email':staff.staffemail,
        'photo':staff.photo.url,
    }
    return JsonResponse({'status': 'ok', 'data': data})



def insert_noti(request):
    lid=request.POST['hid']
    sid=request.POST['sid'].split(",")[-2]
    emo=request.POST['sid'].split(",")[-1]
    print(sid,emo)
    print(lid)
    obh=hall_allocation.objects.filter(HALL_NAME__id=lid,TIMETABLE__EXAM__date=datetime.today())
    # print(datetime.today())
    # obh=hall_allocation.objects.filter(TIMETABLE__EXAM__date=datetime.today())
    print(obh)
    if len(obh)>0:
        obt=obh[0].TIMETABLE

        if True:

                obb=notification()
                obb.TT = obt
                obb.STUDENT = Student_table.objects.get(id=sid)
                obb.file=request.FILES["image"]
                obb.date=datetime.today()
                obb.emotion=emo
                obb.time=datetime.now().strftime("%H:%M")
                obb.Status="pending"
                obb.save()
                return JsonResponse({'status': 'ok'})

    return JsonResponse({'status': 'na'})





def view_notifications(request):

    tt_id = request.POST.get('tt_id')
    ob=hall_allocation.objects.get(id=tt_id)
    print(tt_id)
    data = notification.objects.filter(TT_id=ob.TIMETABLE.id).values(
        'id', 'file', 'date', 'time', 'Status','STUDENT__name','emotion'
    )
    print(list(data))
    return JsonResponse({'status': 'ok', 'data': list(data)})






from django.http import StreamingHttpResponse
from .camera import VideoCamera

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame:
            # The 'yield' creates the MJPEG stream structure
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')

def video_feed(request):
    return StreamingHttpResponse(gen(VideoCamera()),
                                 content_type='multipart/x-mixed-replace; boundary=frame')










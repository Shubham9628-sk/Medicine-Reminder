import os

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Medicine, Reminder
from .forms import MedicineForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
import pandas as pd
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from django.core.mail import send_mail

from django.template.loader import get_template
from xhtml2pdf import pisa
from django.db.models import Count

from twilio.rest import Client
from django.conf import settings
from django.http import HttpResponse

from .models import Profile
from .forms import ProfileForm
from django.contrib import messages
from django.http import JsonResponse
from .models import MedicineDatabase
from django.contrib.admin.views.decorators import staff_member_required
from datetime import date

# Create your views here.

def user_login(request):
    if request.user.is_authenticated:

        return redirect('/')

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

        
        return redirect('/')

    else:
             messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


@staff_member_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
@login_required(login_url='/login/')
def home(request):

    medicines = Medicine.objects.filter(
        user=request.user
    )

    total_medicines = medicines.count()

    active_medicines = medicines.filter(
        status='Active'
    ).count()

    completed_medicines = medicines.filter(
        status='Completed'
    ).count()

    expired_medicines = medicines.filter(
        status='Expired'
    ).count()

    context = {

        'medicines': medicines,

        'total_medicines': total_medicines,

        'active_medicines': active_medicines,

        'completed_medicines': completed_medicines,

        'expired_medicines': expired_medicines,
    }

    return render(
        request,
        'home.html',
        {
            'medicines': medicines,

        }
    )
def medicines(request):

    medicines = Medicine.objects.filter(user=request.user)

    return render(request, 'medicines.html', {
        'medicines': medicines
    })
@login_required
def add_medicine(request):

    if request.method == 'POST':

        form = MedicineForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            medicine = form.save(commit=False)

            medicine.user = request.user

            medicine.save()

            return redirect('/')
        else:
            print(form.errors)
    else:

        form = MedicineForm()

    return render(
        request,
        'add_medicine.html',
        {'form': form}
    )
@login_required
def delete_medicine(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    medicine.delete()
    messages.success(request, "Medicine Deleted Successfully!")
    return redirect('home')

@login_required
def update_medicine(request, id):

    medicine = Medicine.objects.get(id=id)

    form = MedicineForm(
        request.POST or None,
        request.FILES or None,
        instance=medicine
    )

    if form.is_valid():

        form.save()

        return redirect('home')

    return render(
        request,
        'update_medicine.html',
        {'form': form}
    )
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Account Created Successfully'
            )

            return redirect('/login/')

    else:

        form = UserCreationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

        
            if user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('home')

    return render(request, 'login.html')
def user_logout(request):
    logout(request)
    return redirect('/login/')

@login_required
def export_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="medicine_report.pdf"'

    p = canvas.Canvas(response)

    medicines = Medicine.objects.all()

    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, "Medicine Report")

    y = 750
    p.setFont("Helvetica", 12)

    for m in medicines:
        line = f"{m.medicine_name} | {m.timing} | {m.start_date} - {m.end_date}"
        p.drawString(50, y, line)
        y -= 25

    p.save()
    return response

def export_excel(request):
    medicines = Medicine.objects.all().values()

    df = pd.DataFrame(list(medicines))

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=medicines.xlsx'

    df.to_excel(response, index=False)
    return response

@login_required
def send_reminder(request):

    send_mail(
        'Medicine Reminder',
        '⏰ Time to take your medicine!',
        'srivastavshubhamkumar7721@gmail.com',
        [request.user.email],
        fail_silently=False,
    )
    messages.success(request, "Reminder Sent Successfully!")

    return HttpResponse("Reminder Sent Successfully!")

@login_required
def pdf_report(request):

    medicines = Medicine.objects.filter(user=request.user)

    template = get_template('pdf_report.html')

    html = template.render({'medicines': medicines})

    response = HttpResponse(content_type='application/pdf')

    response['Content-Disposition'] = 'filename="report.pdf"'

    pisa.CreatePDF(html, dest=response)

    return response

@login_required
def whatsapp_reminder(request):

    account_sid = settings.TWILIO_ACCOUNT_SID
    auth_token = settings.TWILIO_AUTH_TOKEN

    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body='⏰ Time to take your medicine!',
        from_='whatsapp:+14155238886',
        to='whatsapp:+919628097721'
    )
    
    messages.success(request, "WhatsApp Reminder Sent!")

    return HttpResponse("Message Sent Successfully")

@login_required
def toggle_dark_mode(request):

    profile = request.user.profile

    profile.dark_mode = not profile.dark_mode

    profile.save()

    return redirect('/')

@login_required
def profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    form = ProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=profile
    )

    if form.is_valid():

        form.save()

        messages.success(request, "Profile Updated Successfully!")
        return redirect('/profile/')

    return render(request, 'profile.html', {
        'form': form
    })
    
    
def edit_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)

    if request.method == 'POST':
        medicine.medicine_name = request.POST.get('medicine_name')
        medicine.dosage = request.POST.get('dosage')
        medicine.time = request.POST.get('time')
        medicine.save()

        messages.success(request, "Medicine Updated Successfully!")
        return redirect('home')

    return render(request, 'edit_medicine.html', {
        'medicine': medicine
    })
    
    
def medicine_report(request):

    medicines = Medicine.objects.all()

    context = {
        'medicines': medicines,
        'now': now(),
    }

    return render(request, 'pdf_report.html', context)




def medicine_search(request):
    query = request.GET.get('term', '')

    medicines = Medicine.objects.filter(
        medicine_name__icontains=query,

    )[:10]

    results = list(medicines.values_list('medicine_name', flat=True))

    return JsonResponse(results, safe=False)

@login_required

def admin_dashboard(request):

    total_users = User.objects.count()
    total_medicines = Medicine.objects.count()

    today_reminders = Reminder.objects.count()

    active_medicines = Medicine.objects.filter(status='Active').count()

    expired_medicines = Medicine.objects.filter(status='Expired').count()

    top_medicines = Medicine.objects.values(
        'medicine_name'
    ).annotate(
        total=Count('medicine_name')
    ).order_by('-total')[:5]

    recent_medicines = Medicine.objects.order_by('-created_at')[:5]

    reminders = Reminder.objects.order_by('-id')[:5]

    context = {
        'total_users': total_users,
        'total_medicines': total_medicines,
        'today_reminders': today_reminders,
        'active_medicines': active_medicines,
        'expired_medicines': expired_medicines,
        'top_medicines': top_medicines,
        'recent_medicines': recent_medicines,
        'reminders': reminders,
    }

    return render(request, 'admin_dashboard.html', context)


@login_required    
def analytics(request):

    medicines = Medicine.objects.filter(
        user=request.user
    )

    total = medicines.count()

    taken = medicines.filter(
        status='Taken'
    ).count()

    pending = medicines.filter(
        status='Pending'
    ).count()

    missed = medicines.filter(
        status='Missed'
    ).count()

    medicine_data = medicines.values(
        'medicine_name'
    ).annotate(
        total=Count('medicine_name')
    )

    labels = []
    data = []

    for item in medicine_data:
        labels.append(item['medicine_name'])
        data.append(item['total'])

    context = {

        'total': total,
        'taken': taken,
        'pending': pending,
        'missed': missed,

        'labels': labels,
        'data': data,
        
        'medicines': medicines,
    }

    return render(
        request,
        'analytics.html',
        context
    )
    
@login_required
def send_reminder(request):

    send_mail(
        'Medicine Reminder',
        '⏰ Time to take your medicine!',
        'srivastavshubhamkumar7721@gmail.com',
        [request.user.email],
        fail_silently=False,
    )

    messages.success(request, "Reminder Sent Successfully!")

    return HttpResponse("Reminder Sent Successfully!")
    

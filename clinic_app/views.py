from django.shortcuts import render,redirect,get_object_or_404
from .models import Appointment,ClinicSettings
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def home_view(request):
    clinic = ClinicSettings.objects.first()
    if request.method == "POST":
        if clinic and not clinic.is_subscription_active:
            messages.error(request,"عذرا،الحجوزات متوقفة حاليا لانتهاء فترة الاشتراك.")
            return redirect('home')
        Appointment.objects.create(
            patient_name=request.POST.get('name'),
            phone_number=request.POST.get('phone'),
            date=request.POST.get('date'),
            time_slot=request.POST.get('time')
        )
        messages.success(request,"تم إرسال طلب الحجز بنجاح! سنتواصل معك قريبا")
        return redirect('home')
    return render(request,'index.html',{'clinic':clinic})
@login_required
def clinic_settings(request):

    
    clinic, created = ClinicSettings.objects.get_or_create(id=1)
    if request.method == "POST":
        print(" تم استقبال الطلب")
        clinic.name = request.POST.get('name')
        clinic.price = request.POST.get('price')


        if request.FILES.get('logo'):
            clinic.logo = request.FILES.get('logo')
            clinic.save()
            messages.success(request,'تم تحديث إعدادات العيادة بنجاح')
        return redirect('clinic_settings')
    return render(request,'settings.html',{'clinic':clinic})

@login_required
def doctor_dashboard(request):
    appointments = Appointment.objects.all().order_by('-date','-time_slot')
    return render(request,'dashboard.html',{'appointments':appointments})

@login_required
def update_status(request,pk,status):
    appointment = get_object_or_404(Appointment,pk=pk)
    appointment.status = status
    appointment.save()
    messages.info(request,f"تم تحديث حالة الموعد{appointment.patient_name}")
    return redirect('dashboard')
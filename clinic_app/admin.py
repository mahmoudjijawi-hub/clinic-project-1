from django.contrib import admin
from .models import ClinicSettings,Appointment

# Register your models here.
@admin.register(ClinicSettings)
class ClinicSettingsAdmin(admin.ModelAdmin):
    list_display = ('name','price','subscription_end_date','is_subscription_active')
    list_editable = ('price','subscription_end_date')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient_name','phone_number','date','time_slot','status')
    list_filter = ('status','date')
    search_fields = ('patient_name','phone_number')
    ordering = ('-date','-time_slot')

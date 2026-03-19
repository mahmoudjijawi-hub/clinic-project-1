from django.db import models
from django.utils import timezone

# Create your models here.
class ClinicSettings (models.Model):
    name = models.CharField(max_length=200,default="عيادة النخبة الطبية",verbose_name="اسم العيادة")
    price = models.DecimalField(max_digits=10,decimal_places=2,default=200.00,verbose_name="سعر الكشفية")
    subscription_end_date = models.DateField(verbose_name="تاريخ انتهاء الإشتراك")
    @property
    def is_subscription_active(self):
        return timezone.now().date() <= self.subscription_end_date
    def __str__(self):
        return self.name

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending','قيد الإنتظار'),
        ('confirmed','تم التأكيد'),
        ('completed','اكتملت'),
        ('cancelled','ملغاة'),
    ]
    patient_name = models.CharField(max_length=100,verbose_name="اسم المريض")
    phone_number = models.CharField(max_length=15,verbose_name="رقم الهاتف")
    date = models.DateField(verbose_name="تاريخ الحجز")
    time_slot = models.TimeField(verbose_name="الوقت")
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    created_at = models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.patient_name} - {self.date}"


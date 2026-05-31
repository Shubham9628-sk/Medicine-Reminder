from django.db import models
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404, redirect



class Medicine(models.Model):
    
    FREQUENCY_CHOICES = [
        ('Once Daily', 'Once Daily'),
        ('Twice Daily', 'Twice Daily'),
        ('Three Times Daily', 'Three Times Daily'),
        ('Weekly', 'Weekly'),
    ]
       
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    medicine_name = models.CharField(max_length=200)

    dosage = models.CharField(max_length=100)

    timing = models.TimeField()
    frequency = models.CharField(
        max_length=50,
        choices=FREQUENCY_CHOICES
    )
    

    start_date = models.DateField()

    end_date = models.DateField()
    status = models.CharField(max_length=20,default='Pending')

    medicine_image = models.ImageField(
        upload_to='medicines/',
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):

        return self.medicine_name
    
# def edit_medicine(request, medicine_id):
#     medicine = get_object_or_404(Medicine, id=medicine_id)

#     if request.method == 'POST':
#         medicine.medicine_name = request.POST.get('medicine_name')
#         medicine.dosage = request.POST.get('dosage')
#         medicine.timing = request.POST.get('timing')
#         medicine.save()

#         return redirect('home')

#     return render(request, 'edit_medicine.html', {
#         'medicine': medicine
#     })    


class Reminder(models.Model):

    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.CASCADE
    )

    reminder_time = models.TimeField()

    status = models.BooleanField(default=False)

    def __str__(self):

        return str(self.reminder_time)

class ReminderLog(models.Model):

    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.CASCADE
    )

    reminder_date = models.DateField()

    reminder_time = models.TimeField()

    sent = models.BooleanField(default=False)
    
    
class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone_number = models.CharField(max_length=15)

    dark_mode = models.BooleanField(default=False)

    profile_image = models.ImageField(
        upload_to='profiles/',
        null=True,
        blank=True
    )

    def __str__(self):

        return self.user.username
    
class MedicineDatabase(models.Model):

    medicine_name = models.CharField(max_length=200)

    use_for = models.CharField(max_length=200)

    dosage = models.CharField(max_length=100)

    description = models.TextField()

    def __str__(self):

        return self.medicine_name
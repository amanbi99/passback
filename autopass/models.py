from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, FileExtensionValidator
from django.utils import timezone
from PIL import Image
from io import BytesIO
from django.core.files import File
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
# Create your models here.


SITE_CHOICES = [
        ("Addis Ababa", "Addis Ababa/Addis Ababa"),
        ("samara", "Afar/Samara"),
        ("Bahir Dar", "Amhara/Bahir Dar"),
        ("Dessie", "Amhara/Dessie"),
        ("Hossana", "Central Ethiopia Regional State/Hossana"),
        ("Dire Dawa", "Dire Dawa/Dire Dawa"),
        ("Gambella", "Gambella/Gambella"),
        ("Adama", "Oromia/Adama"),
        ("Jimma", "Oromia/Jimma"),
        ("Hawassa", "Sidama/Hawassa"),
        ("Jigjiga", "Somali/Jigjiga"),
        ("Mekelle", "Tigray/Mekelle"),
    ]


class User(AbstractUser):
    balance = models.PositiveIntegerField(default=0, help_text="User's balance in birr")
    phone_number = models.CharField(max_length=15, blank=True, null=True, help_text="User's phone number")
    pass

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Applicant(TimeStampedModel):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('submitted', 'Submitted'),
        ('failed', 'Failed'),
    ]

    APP_TYPE_CHOICES = [
        ('new', 'New Passport'),
        # ('renewal', 'Renewal/Replacement'),
        # ('lost', 'Lost/Stolen'),
        # ('correction', 'Correction'),
    ]

    

    ADDRESS_CHOICES = [
        ('Addis Ababa', 'Addis Ababa'),
        ('Afar', 'Afar'),
        ('Amhara', 'Amhara'),
        ('Benishangul-Gumuz', 'Benishangul-Gumuz'),
        ('Central Ethiopia Regional State', 'Central Ethiopia Regional State'),
        ('Dire Dawa', 'Dire Dawa'),
        ('Gambella', 'Gambella'),
        ('Harari', 'Harari'),
        ('Oromia', 'Oromia'),
        ('Sidama', 'Sidama'),
        ('Somali', 'Somali'),
        ('South Ethiopia Regional State', 'South Ethiopia Regional State'),
        ('South West Ethiopia Peoples', 'South West Ethiopia Peoples'),
        ('Tigray', 'Tigray'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    MARITAL_CHOICES = [
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Divorced', 'Divorced'),
        ('Widowed', 'Widowed'),
    ]

    SIZE_CHOICES = [
        ('32', '32 pages'),
        ('64', '64 pages'),
        ('92', '92 pages'),
    ]

    PAYMENT_CHOICES = [
        ('cbe', 'CBE Mobile Banking'),
        ('cbe_birr', 'CBE Birr'),
        ('tele', 'Tele Birr'),
    ]

    # user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applicants', help_text="User who submitted the application")
    front_id = models.PositiveIntegerField(default=0, help_text="User's balance in birr")
    user_email = models.EmailField(max_length=254, help_text="Email of the user who submitted the application", default='g@g.com')
    user_phone_number = models.CharField(max_length=15, blank=True, null=True, help_text="Phone number of the user who submitted the application")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    # application details
    app_type = models.CharField("Type of application", max_length=10, choices=APP_TYPE_CHOICES, default='new', help_text="Type of application")
    site = models.CharField("Application site", max_length=50, choices=SITE_CHOICES, default='Hawassa', help_text="Site of application")

    # personal details
    def validate_date(d):
        if d > timezone.now().date():
            raise ValidationError("Date cannot be in the future")
    def validate_phone_number(phone):
        if (not phone.isdigit()) or (len(phone) != 10) or (not phone.startswith('09')):
            raise ValidationError("Phone number must be at least 10 digits long and contain only numbers starting with '09'")
        
    first_name = models.CharField(max_length=50, help_text="Applicant's first name")
    middle_name = models.CharField(max_length=50, help_text="Applicant's middle name")
    last_name = models.CharField(max_length=50, help_text="Applicant's last name")
    geez_first_name = models.CharField(max_length=50, help_text="Applicant's first name in Geez")
    geez_middle_name = models.CharField(max_length=50, help_text="Applicant's middle name in Geez")
    geez_last_name = models.CharField(max_length=50, help_text="Applicant's last name in Geez")
    birth_date = models.DateField(validators=[validate_date], help_text="Applicant's date of birth")
    birth_place = models.CharField(max_length=50, help_text="Applicant's birth place")
    birth_certificate_number = models.CharField(max_length=50, blank=True, null=True, help_text="Applicant's birth certificate number")
    phone_number = models.CharField(max_length=10, validators=[validate_phone_number], help_text="Applicant's phone number")
    email = models.EmailField(blank=True, null=True, help_text="Applicant's email address")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES,  help_text="Applicant's Gender")
    marital_status = models.CharField(max_length=10, choices=MARITAL_CHOICES,  help_text="Applicant's Marital Status")
    under_18 = models.BooleanField(default=False, help_text="Is the applicant under 18 years old?")
    # address details
    address_region = models.CharField(max_length=50, choices=ADDRESS_CHOICES, default='Sidama', help_text="Applicant's address region")
    address_city = models.CharField(max_length=50, help_text="Applicant's address city")

    # passport details
    passport_size = models.CharField(max_length=3, choices=SIZE_CHOICES, default='32', help_text="Passport Number of pages")

    # attached documents
    def validate_image(fieldfile_obj):
        filesize = fieldfile_obj.file.size
        megabyte_limit = 1.0
        if filesize > megabyte_limit*1024*1024:
            raise ValidationError("Max file size is %s MB" % str(megabyte_limit))
        
    birth_certificate = models.ImageField(upload_to='documents/birth_certificates/%Y/%m/%d/', null=False, blank=False, 
                                          validators=[validate_image, FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])], help_text="Upload birth certificate of Applicant")
    id_card = models.ImageField(upload_to='documents/id_cards/%Y/%m/%d/', null=False, blank=False, 
                                validators=[validate_image, FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])], help_text="Upload ID card of Applicant/Guardian")
    # photo = models.ImageField(upload_to='documents/photos/%Y/%m/%d/', null=True, blank=True, validators=[validate_image], help_text="Upload passport photo")
    # old_passport = models.ImageField(upload_to='documents/old_passports/%Y/%m/%d/', null=True, blank=True, validators=[validate_image], help_text="Upload old passport if applicable")

    # payment details
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='cbe', help_text="Payment method used")

    #submission details
    submitted_at = models.DateTimeField(null=True, blank=True, help_text="Date and time of submission")
    app_no = models.CharField(max_length=50, null=True, blank=True, help_text="Unique application number")
    order_no = models.CharField(max_length=50, null=True, blank=True, help_text="order number for payment")
    failed_reason = models.TextField(null=True, blank=True, help_text="Reason for failure if applicable")
    atemptes = models.PositiveIntegerField(default=0, help_text="Number of attempts made so far")
    synced_to_front = models.BooleanField(default=False, help_text="Has the application been synced to the front end?")

    def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._current_birth_certifcate_path = self.birth_certificate.path if self.birth_certificate else None
            self._current_id_card_path = self.id_card.path if self.id_card else None

    # before saving the instance we’re reducing the image and checking under 18 age
    def reduce_image_size(self, document):
        img = Image.open(document)
        thumb_io = BytesIO()
        quality = max((int(60 * 1024 * 1024 * 0.1 / document.size)), 5)  # Calculate quality based on original size, 60% if 100KB, otherwise reduce up to 5% quality
        print(f"Reducing image size to {quality}% for {document.name}")
        img.save(thumb_io, 'jpeg', quality=quality) # compress image
        new_image = File(thumb_io, name=document.name)
        return new_image
    
    def clean(self):
        super().clean()
        today = timezone.now().today()
        age = today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        if (not self.under_18) and (age < 18):
            raise ValidationError("If the applicant is under 18 years old, Please check the under 18 checkbox.")
        elif self.under_18 and (age >= 18):
            raise ValidationError("If the applicant is above 18 years old, Please uncheck the under 18 checkbox.")


    def save(self, *args, **kwargs):
        if not self.pk:  # Only reduce image size if this is a new instance
            if self.birth_certificate.size > 1024 * 1024 * 0.15:  # Check if the file size is greater than 150KB
                self.birth_certificate = self.reduce_image_size(self.birth_certificate)
                
            if self.id_card.size > 1024 * 1024 * 0.15:  # Check if the file size is greater than 150KB
                self.id_card = self.reduce_image_size(self.id_card)
        else:
            # Check if the file paths have changed(i.e., if the files have been updated)
            if self.birth_certificate and self.birth_certificate.path != self._current_birth_certifcate_path:
                if self.birth_certificate.size > 1024 * 1024 * 0.15:
                    self.birth_certificate = self.reduce_image_size(self.birth_certificate)
                    self._current_birth_certifcate_path = self.birth_certificate.path
            if self.id_card and self.id_card.path != self._current_id_card_path:
                if self.id_card.size > 1024 * 1024 * 0.15:
                    self.id_card = self.reduce_image_size(self.id_card)
                    self._current_id_card_path = self.id_card.path

        super().save(*args, **kwargs)

    # delete the old files when the instance is deleted
    def delete(self, *args, **kwargs):
        if self.birth_certificate:
            self.birth_certificate.delete()  # Delete the file from storage
        if self.id_card:
            self.id_card.delete()  # Delete the file from storage
        super().delete(*args, **kwargs)


    

    def __str__(self):
        return f"{self.user_email} -- {self.first_name} {self.middle_name} {self.last_name} - {self.app_type} ({self.status})"

# class Transaction(TimeStampedModel):
#     user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
#     tr_id = models.CharField(max_length=100, unique=True, help_text="Transaction ID")  # Unique transaction ID
#     amount = models.PositiveIntegerField(validators=[MinValueValidator(1000, message="Minimum amount is 1000 birr")], help_text="Amount in Birr")
#     transaction_source = models.CharField(max_length=50, help_text="e.g., 'cbe', 'telel'")  # e.g., 'cbe', 'telel'
#     description = models.TextField(blank=True, null=True)
#     approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_transactions', help_text="User who approved the transaction")
#     def __str__(self):
#         return f"{self.amount} by {self.user.username} on {self.created_at}"
    

class ProxyServer(TimeStampedModel):
    url = models.CharField(max_length=255, unique=True, help_text="Proxy server URL")
    is_active = models.BooleanField(default=True, help_text="Is this proxy server currently active?")
    name = models.CharField(max_length=100, blank=False, null=False, help_text="Name of the proxy server")

    def clean(self):
        if not self.url.startswith('http://') and not self.url.startswith('https://'):
            raise ValidationError("Proxy URL must start with 'http://' or 'https://'")

    def __str__(self):
        return f"{self.name} ({'Active' if self.is_active else 'Inactive'}) - {self.url}"

    class Meta:
        verbose_name = "Proxy Server"
        verbose_name_plural = "Proxy Servers"

class Config(TimeStampedModel):
    probe_site = models.CharField(max_length=50, choices=SITE_CHOICES, default='Hawassa', help_text="Site to probe for availability")
    probe_interval = models.PositiveIntegerField(default=10, help_text="Interval in seconds to probe the site for availability")
    proxy_multiplier = models.PositiveIntegerField(default=4, help_text="number of instance per proxy url")
    max_probe_time = models.TimeField(null=True, blank=True, help_text="end probe time")


    def __str__(self):
        return f"Config: {self.probe_site} every {self.probe_interval} seconds"
    
    def clean(self):
        if Config.objects.exists() and not self.pk:
            raise ValidationError("Only one Config instance is allowed. Please update the existing one instead of creating a new one.")
    
    class Meta:
        verbose_name = "Configuration"
        verbose_name_plural = "Configurations"

class EmailTask(TimeStampedModel):
    user_email = models.EmailField(max_length=254, help_text="Email of the user to whom the email task is associated", unique=True, default='g@g.com')
    applicant = models.ManyToManyField(Applicant, related_name='email_tasks', help_text="applications associated with this email task", blank=True)
    status = models.CharField(max_length=20, default='pending', help_text="Status of the email task (e.g., 'pending', 'sent', 'failed')")
    error_message = models.TextField(blank=True, null=True, help_text="Error message if the email sending fails")

    def __str__(self):
        return f"Email: {self.user_email} - submmitions: {self.applicant.count()}"

# @receiver(post_save, sender=EmailTask)
# def clear_email_task_hook(sender, instance, **kwargs):
#     if instance.status != 'pending':
#         instance.delete()  # Clear the email task if it has been sent successfully

@receiver(post_delete, sender=Applicant)
def delete_image_hook(sender, instance, using, **kwargs):
    if instance.birth_certificate:
            instance.birth_certificate.delete()  # Delete the file from storage
    if instance.id_card:
        instance.id_card.delete()  # Delete the file from storage
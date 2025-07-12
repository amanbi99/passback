from django.contrib import admin
from .models import User, Applicant, ProxyServer, Config, EmailTask
# Register your models here.

admin.site.register(User)
admin.site.register(Applicant)
admin.site.register(ProxyServer)
admin.site.register(Config)
admin.site.register(EmailTask)
from django.contrib import admin
from .models import Bus, Staff, User, Route, BusRoute, Logs, Setting
# Register your models here.

admin.site.register(Bus)
admin.site.register(Staff)
admin.site.register(User)
admin.site.register(Route)
admin.site.register(BusRoute)
admin.site.register(Logs)
admin.site.register(Setting)

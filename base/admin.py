from django.contrib import admin

# Register your models here.

from .models import Room, TOPIC, Message

admin.site.register(Message) #So that we can see this model into the django's admin panel
admin.site.register(Room)
admin.site.register(TOPIC)
from django.contrib import admin
from .models import Flock, FeedInventory, EggProduction

# This tells Django to show your models in the admin dashboard
admin.site.register(Flock)
admin.site.register(FeedInventory)
admin.site.register(EggProduction)
from django.contrib import admin
from .models import Posts,Likes,Savepost,Comments,Follow,Profile

# Register your models here.
admin.site.register(Posts)
admin.site.register(Likes)
admin.site.register(Savepost)
admin.site.register(Comments)
admin.site.register(Follow)
admin.site.register(Profile)
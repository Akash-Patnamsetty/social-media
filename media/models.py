from django.db import models
from django.contrib.auth.models import User
#E:\ak productions\django\mark4\Scripts\mysocial\media\static\default\Solid-Black-Website-Background.jpg E:\ak productions\django\mark4\Scripts\mysocial\media\static\default\wallpaper.jpg
# Create your models here.
def default_background_pic():
    return "media/defaults/backgroundpic.jpg"
class Posts(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    pic=models.ImageField(upload_to="static/images",null=True,blank=True)
    content=models.TextField(max_length=300)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user}"
class Profile(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    background_pic=models.ImageField(upload_to="static/images",default="static/defaults/backgroundpic.jpg",blank=True,null=True)
    profile_pic=models.ImageField(upload_to="static/images",default="static/defaults/profilepic.jpg",blank=True,null=True)
    bio=models.TextField(max_length=300)
    def __str__(self):
        return f"{self.user}"

class Likes(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    post=models.ForeignKey(Posts,on_delete=models.CASCADE,related_name="Likes")
    def __str__(self):
        return f"{self.user}"
class Savepost(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    post=models.ForeignKey(Posts,on_delete=models.CASCADE,related_name="Savepost")
    def __str__(self):
        return f"{self.user}"
    
class Comments(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    post=models.ForeignKey(Posts,on_delete=models.CASCADE,related_name="Comments")
    cmt=models.TextField(max_length=3000)
    commenttime=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user}"
    
class Follow(models.Model):
    followers=models.ForeignKey(User,on_delete=models.CASCADE,related_name="following")
    following=models.ForeignKey(User,on_delete=models.CASCADE,related_name="followers")
    commenttime=models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together=("followers","following")

    def __str__(self):
        return f"{self.followers} follows {self.following} "


from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from django.http import HttpResponse,JsonResponse
from .models import Posts,Likes,Profile,Savepost,Comments
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import json 



def login_page(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("passwordlogin")
        email=request.POST.get("email"),
        print(email)
        print(username,password)
        user=authenticate(username=username,password=password)
        print(user)
        if user:
            login(request,user)
            return redirect("home")
        else:
            messages.error(request,"invalid credentials")
            return redirect("login_page")
    return render(request,"siginlogin.html")


'''def signup(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=User.objects.create_user(username=username,password=password)
        user.save()
        profiles=Profile.objects.create(user=user)
        return redirect("login_page")
    return render(request,"registration.html")'''
'''def mainloginpagecss(request):
    print("login(request,user)")
    return render(request,"siginlogin.html")'''
def signup(request):
    if request.method=="POST":
        data=json.loads(request.body)
        username=data.get("username")
        password=data.get("password")
        email=data.get("email")
        name=data.get("frist_name")
        user=User.objects.create_user(username=username,password=password)
        user.save()
        profiles=Profile.objects.create(user=user)
        return JsonResponse({"success":True})   
    return JsonResponse({"error":False})
   


#@login_required
def home(request):
    posts=Posts.objects.all().order_by("-created_at")
    return render(request,"demo.html",{"posts":posts})

def addlike(request,id):
    Likes.objects.create(user=request.user,posts=id)
    return redirect("home")

def profile(request,use):
    uses=get_object_or_404(User,username=use)
    prof=Profile.objects.filter(user=uses)
    v=Posts.objects.filter(user=uses)
    #v=allposts.filter()
    totalposts=v.count
    return render(request,"profile.html",{"prof":v,"tota  lposts":totalposts,"username":uses,"profile":prof})

def save_post(request):
    if request.method=="POST":
        data=json.loads(request.body)
        post_id=data.get("post_id")
        status=data.get("status")
        post=get_object_or_404(Posts,id=post_id)
        if status:
            Savepost.objects.get_or_create(user=request.user,post=post)
            return JsonResponse({"message":"recived"})
        else:
            Savepost.objects.filter(user=request.user,post=post).delete()
            return JsonResponse({"message":"removed"})
    return JsonResponse({"message":"invalid"})

def like_post(request):
    if request.method=="POST":
        data=json.loads(request.body)
        post_id=data.get("post_id")
        status=data.get("status")
        post=get_object_or_404(Posts,id=post_id)
        if status:
            Likes.objects.get_or_create(user=request.user,post=post)
            
        else:
            Likes.objects.filter(user=request.user,post=post).delete()
        counts=Likes.objects.filter(post=post).count()
        print(counts)
        return JsonResponse({"message":"added","counts":counts})
    return JsonResponse({"message":"invalid"})

def add_comment(request):
    if request.method=="POST":
        data=json.loads(request.body)
        post_id=data.get("post_id")
        comment=data.get("comment")
        post=get_object_or_404(Posts,id=post_id)
        print(post_id,comment,request.user)
        Comments.objects.get_or_create(user=request.user,post=post,cmt=comment)
        comment=Comments.objects.filter(post=post).order_by("-commenttime")
        comment_data = [
            {
                "user": c.user.username,
                "comment": c.cmt,
                "created_at": c.commenttime.strftime("%Y-%m-%d %H:%M:%S"),
            }
            for c in comment
        ]
        print(comment_data)
        return JsonResponse({"status":"success","message": "Comment added successfully!","comments": comment_data})

    return JsonResponse({"status": "error", "message": "Invalid request method"})




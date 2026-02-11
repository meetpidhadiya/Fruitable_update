from django.shortcuts import render,redirect,HttpResponse
from .models import *
from django.contrib import messages




# Create your views here.
# def crud(request):
#     uid=user.objects.all()
#     context={
#         "uid":uid
#     }
#     return render(request,"crud.html",context)
def login(request):
    return render(request,"login.html")

def register(request):
    return render(request,"register.html")

def createuser(request):
    if request.POST:
        fullname=request.POST["fullname"]
        email=request.POST["email"]
        username=request.POST["username"]
        password=request.POST["password"]
        password=request.POST.get("password")
        confirm_password=request.POST.get("confirm_password")
        if password!=confirm_password:
            messages.error(request,"password does'nt match")
            return render(request,"register.html")
        else:
            messages.success(request,"Registration Success")
            user.objects.create(fullname=fullname,email=email,username=username,password=password)
            return redirect("login")
        # return redirect("login")
    else:
        return render(request,"login.html")

def check(request):
    if request.method == "POST":
        newemail = request.POST.get("email")
        newpass = request.POST.get("password")

        try:
            loginuser = user.objects.get(email=newemail)

            if newpass == loginuser.password:
                messages.success(request,"USER REGISTERED")
                return redirect("index")
            else:
                messages.error(request,"Invalid password")
                return redirect("login")

        except user.DoesNotExist:
            messages.error(request,"No User found")
            return redirect("login")

    return redirect("login")
# def create(request):
#     if request.POST:
#         name=request.POST["name"]
#         email=request.POST["email"]
#         phone_no=request.POST["phone_no"]
#         address=request.POST["address"]
#         user.objects.create(name=name,email=email,phone_no=phone_no,address=address)
#         return redirect("crud")
#     else:
#         return render(request,"crud.html")

# def update(request,id):
#     uid=user.objects.get(id=id)
#     if request.POST:
#         name=request.POST["name"]
#         email=request.POST["email"]
#         phone_no=request.POST["phone_no"]
#         address=request.POST["address"]
#         uid.name=name
#         uid.email=email
#         uid.phone_no=phone_no
#         uid.address=address
#         uid.save()
#         return redirect("crud")
#     else:
#         return render(request,"crud.html")

# def delete(request,id):
#     uid=user.objects.get(id=id)
#     uid.delete()
#     return redirect("crud")

def index(request):
    category_id = request.GET.get('category')


    if category_id:
        pid = new_products.objects.filter(category_id=category_id)
    else:
        pid = new_products.objects.all()

    cid = Category.objects.all()

    return render(request, 'index.html', {
        'pid': pid,
        'cid': cid
    })
# def shop(request):
#     category_id = request.GET.get('category')
#     return HttpResponse(f"Category ID = {category_id}")


def shop(request):
    category_id = request.GET.get('category')

    if category_id:
        pid = new_products.objects.filter(category_id=category_id)
    else:
        pid = new_products.objects.all()

    cid = Category.objects.all()

    return render(request, 'shop.html', {
        'pid': pid,
        'cid': cid
    })



def shop_detail(request):
    return render(request,"shop_detail.html")
def cart(request):
    return render(request,"cart.html")
def contact(request):
    return render(request,"contact.html")
def chackout(request):
    return render(request,"chackout.html")
def notfound(request):
    return render(request,"404.html")
def testimonial(request):
    return render(request,"testimonial.html")

def admin_panel(request):
    return render(request,"admin_panel.html")
def crud(request):
    return render(request,"crud.html")


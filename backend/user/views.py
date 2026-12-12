from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializer import userSerializer
from django.core.mail import send_mail
from django.conf import settings
from django.core.cache import cache
import random
from .models import usermodel
from django.contrib.auth.hashers import check_password
# Create your views here.
@api_view(["POST"])
def  adduser(request):
    email=request.data.get("email")
    name=request.data.get("name")
    password=request.data.get("password")
    if not email:
        return Response(
            {"message": "Email is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    otp=random.randint(100000,999999)
    
    
    cache.set(f"otp:{email}",str(otp),timeout=300)
    cache.set(f"name:{email}",str(name),timeout=300)
    cache.set(f"pass:{email}",str(password),timeout=300)
    send_mail(
        subject="Stock market analyzer email verification",
        message=f"you otp is {otp} , it will expiry in 5 minutes",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )
    return Response({"message":"email send successfully","otp":otp},status=status.HTTP_200_OK)


@api_view(["POST"])
def checkotp(request):
    email=request.data.get("email")
    sendotp=request.data.get("sotp")
    name=cache.get(f"name:{email}")
    password=cache.get(f"pass:{email}")

    savedotp=cache.get(f"otp:{email}")

    if not savedotp:
        return Response(
            {"message": "OTP expired or not requested"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if str(sendotp) != savedotp:
        return Response(
            {"message": "Invalid OTP"},
            status=status.HTTP_400_BAD_REQUEST
        )

    contents={"email":email,"name":name,"password":password}
    content=userSerializer(data=contents)
    if content.is_valid() :
        content.save()
        cache.delete(f"otp:{email}")
        return Response({"message":"saved successfully"},status=status.HTTP_201_CREATED,)
    return Response({"message":content.errors},status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def checkuser(request):
     email=request.data.get("email")
     password=request.data.get("password")

     user=usermodel.objects.filter(email=email).first()
     if not user:
         return Response({"message":"invalid email or password"},status=status.HTTP_401_UNAUTHORIZED)
     if password==user.password:
         return Response({"message":"login sucessfull"},status=status.HTTP_200_OK,)
     else :
         return Response({"message":"invalid email or password"},status=status.HTTP_401_UNAUTHORIZED)
from django.shortcuts import render
from rest_framework.decorators import api_view
import requests
from rest_framework.response import Response

# Create your views here.
@api_view(["POST"])
def requestflask(request):
    stockname=request.data.get("stock_name")
    res=requests.post(" http://127.0.0.1:5000/stockanalysis",
                      json={
                          "stock_name":stockname
                      },
                      timeout=100)
    res.raise_for_status()

    return Response({
        "success":True,
        "message":res.json()
    },status=201)
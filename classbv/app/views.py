from django.shortcuts import render

# Create your views here.
from django.views.generic import View, TemplateView
from django.http import HttpResponse
from app.forms import *

def FBV(request):
    return HttpResponse('<h1>This is function based view</h1>')

class CBV(View):
    def get(self,request):
        return HttpResponse('<h1>This is class based view</h1>')

def FBV_template(request):
    return render(request,'FBV_template.html')

class CBV_template(View):
    def get(self,request):
            return render(request,'CBV_template.html')


def insert_fbv(request):
     ES=StudenForm()
     d={'ES':ES}
     if request.method=='POST':
          SFDO=StudenForm(request.POST)
          if SFDO.is_valid():
              SFDO.save()
              return HttpResponse('Data is inserted')
     return render(request,'insert_fbv.html',d)

class insert_cbv(View):
     def get(self,request):
          ES=StudenForm()
          d={'ES':ES}
          return render(request,'insert_cbv.html',d)
     def post(self,request):
          SFDO=StudenForm(request.POST)
          if SFDO.is_valid():
               SFDO.save()
               return HttpResponse('Data is inserted')
          

class templateview(TemplateView):
     template_name='templateview.html'
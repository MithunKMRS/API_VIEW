from django.shortcuts import render
from rock.serializers import *
from rock.models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.
@api_view(['GET','POST'])
def StudentCrud(request):
    POO=Student.objects.all()
    JSO=StudentMSerializer(POO,many=True)
    return Response(JSO.data)

class StudentCRUD(APIView):
    def get(self,request,pk=None):
        if pk==None:
            POO=Student.objects.all()
            JSO=StudentMSerializer(POO,many=True)
            return Response(JSO.data)
        else:
            PO=Student.objects.get(pk=pk)
            JO=StudentMSerializer(PO)
            return Response(JO.data)

    def post(self,request,pk=None):
        JD=request.data
        PO=StudentMSerializer(data=JD)
        if PO.is_valid():
            PO.save()
            return Response({'Created':'New Object is Created'})
        else:
            return Response ({'Error':'Invalid Data'})

    def put(self,request,pk=None):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        PO=StudentMSerializer(SO,data=JD)
        if PO.is_valid():
            PO.save()
            return Response ({'Update':'New Object is Updated '})
        else:
            return Response({'Error':'Invalid '})

    def patch(self,request,pk=None):
            JD=request.data
            SO=Student.objects.get(pk=pk)
            PO=StudentMSerializer(SO,data=JD,partial=True)
            if PO.is_valid():
                PO.save()
                return Response ({'Update':'New Object is Updated '})
            else:
                return Response({'Error':'Invalid '})

    def delete(self,request,pk=None):
        PO=Student.objects.get(pk=pk)
        PO.delete()
        return Response ({'Deleted'})




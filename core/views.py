import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UploadedFileSerializer, ProcessedDataSerializer
from .models import UploadedFile, ProcessedData
from .utils import process_file

class UploadFileView(APIView):
    def post(self, request):
        s=UploadedFileSerializer(data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data, status=201)
        return Response(s.errors, status=400)

class ProcessFileView(APIView):
    def post(self, request):
        try:
            config=json.loads(request.body.decode("utf-8"))
        except:
            return Response({"error":"Invalid or empty JSON body"}, status=400)
        result=process_file(config)
        return Response(result)

class ProcessedDataView(APIView):
    def get(self, request):
        data=ProcessedData.objects.all()
        s=ProcessedDataSerializer(data, many=True)
        return Response(s.data)

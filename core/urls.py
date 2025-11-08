from django.urls import path
from .views import UploadFileView, ProcessFileView, ProcessedDataView

urlpatterns=[
 path('upload/', UploadFileView.as_view()),
 path('process/', ProcessFileView.as_view()),
 path('results/', ProcessedDataView.as_view()),
]

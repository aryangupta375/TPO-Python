from rest_framework import viewsets
from .models import StudentEntity
from .serializers import StudentEntitySerializer

# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):

    queryset = StudentEntity.objects.all()
    serializer_class = StudentEntitySerializer
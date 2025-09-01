from rest_framework import viewsets
from .models import LessonNote
from .serializers import LessonNoteSerializer

class LessonNoteViewSet(viewsets.ModelViewSet):
    queryset = LessonNote.objects.all().order_by('-created_at')
    serializer_class = LessonNoteSerializer

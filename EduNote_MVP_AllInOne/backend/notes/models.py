from django.db import models

class LessonNote(models.Model):
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic



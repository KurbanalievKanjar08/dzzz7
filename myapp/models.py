from django.db import models
from django.core.exceptions import ValidationError

# Эскертүү: Чыныгы долбоордо Article моделинин талаалары кененирээк болот
class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.title

# Модель: Comment
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    username = models.CharField(max_length=100)
    message = models.TextField()
    likes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comment by {self.username} on {self.article.title}"
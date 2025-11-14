from django.db import models


class Comment(models.Model):
    """Model to store user comments with name, email, comment text, and timestamp."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']  # Show newest comments first

    def __str__(self):
        return f"Comment by {self.name} on {self.created_at.strftime('%Y-%m-%d %H:%M')}"

from django.db import models
from django.contrib.auth.models import User
from tinymce.models import HTMLField # Import the rich text field

# Create a Tag model
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Note(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    title = models.CharField(max_length=200)
    # Replace TextField with the rich-text HTMLField
    content = HTMLField()
    # Add a ManyToMany relationship to tags
    tags = models.ManyToManyField(Tag, blank=True, related_name='notes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"'{self.title}' by {self.owner.username}"
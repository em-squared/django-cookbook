from django.db import models


class ExampleModel(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Example'
        verbose_name_plural = 'Examples'
        ordering = ('-created_at',)

    def __str__(self):
        return self.name
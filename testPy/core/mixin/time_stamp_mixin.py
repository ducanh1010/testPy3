from django.db import models


class TimeStampMixin(models.Model):
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField(null=True, blank=True)


    class Meta:
        abstract = True

    def __str__(self):
        return self.updated_at

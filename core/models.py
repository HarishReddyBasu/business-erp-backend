from django.db import models
import uuid

class TimeStampedModel(models.Model):
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    created_by = models.ForeignKey(
        "hr_app.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_created"
    )
    updated_by = models.ForeignKey(
        "hr_app.Employee",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_updated"
    )

    class Meta:
        abstract = True



class UuidCodeModel(models.Model):
    uuid_code = models.CharField(max_length=10,primary_key=True,editable=False)

    CODE_PREFIX = "GEN"

    class Meta:
        abstract = True

    def generate_code(self):
        return f"{self.CODE_PREFIX}{uuid.uuid4().hex[:6].upper()}"

    def save(self, *args, **kwargs):
        if not self.uuid_code:
            self.uuid_code = self.generate_code()
        super().save(*args, **kwargs)

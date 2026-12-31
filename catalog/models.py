from django.db import models
from django.db.models import F, Q

class Marca(models.Model):
    siglas = models.CharField(max_length=10, unique=True, null=True, blank=True)
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "brand"

    def __str__(self):
        return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.CharField("description", max_length=400, blank=True)
    edad_min_meses = models.PositiveIntegerField("minimum age (months)")
    edad_max_meses = models.PositiveIntegerField("maximum age (months)")

    class Meta:
        ordering = ["edad_min_meses", "nombre"]
        verbose_name = "category"
        verbose_name_plural = "categories"
        constraints = [
            models.CheckConstraint(
                condition=Q(edad_max_meses__gte=F("edad_min_meses")),
                name="categoria_edad_max_gte_min",
                violation_error_message="Maximum age can not be lower than minimum age.",
            ),
        ]

    def __str__(self):
        return self.nombre
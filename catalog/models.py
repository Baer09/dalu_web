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

class Producto(models.Model):
    class Condicion(models.TextChoices):
        NUEVO = "nuevo", "Nuevo"
        USADO = "usado", "Usado - como nuevo"
        USADO_GASTADO = "usado_gastado", "Usado - con desgaste, buen estado"

    marca = models.ForeignKey(Marca, verbose_name="brand", on_delete=models.PROTECT)
    categoria = models.ForeignKey(Categoria, verbose_name="category", on_delete=models.PROTECT)
    sku = models.CharField("SKU", max_length=30, unique=True, null=True, blank=True)
    nombre = models.CharField("name", max_length=100)
    descripcion = models.CharField("description", max_length=400, blank=True)
    condicion = models.CharField("condition", max_length=20, choices=Condicion.choices)
    stock = models.PositiveIntegerField(default=0)
    precio_costo = models.DecimalField("cost price (Q)", max_digits=10, decimal_places=2)
    precio_venta = models.DecimalField("sale price (Q)", max_digits=10, decimal_places=2)
    lavable = models.BooleanField("washable", null=True, blank=True)
    usa_baterias = models.BooleanField("uses batteries", default=False)
    activo = models.BooleanField("active", default=True)
    destacado = models.BooleanField("featured", default=False)
    creado = models.DateField("created", auto_now_add=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "product"
        constraints = [
            models.CheckConstraint(
                condition=Q(precio_costo__gt=0),
                name="producto_costo_mayor_0",
                violation_error_message="Cost price must be greater than 0.",
            ),
            models.CheckConstraint(
                condition=Q(precio_venta__gt=F("precio_costo")),
                name="producto_venta_mayor_costo",
                violation_error_message="Sale price must be higher than cost price.",
            ),
        ]

    def __str__(self):
        return self.nombre


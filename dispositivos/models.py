from django.db import models

# ----------------------------
# Modelo Base con atributos comunes
# ----------------------------
class BaseModel(models.Model):
    STATES = [
        ("ACTIVE", "Active"),
        ("INACTIVE", "Inactive"),
    ]

    state = models.CharField(max_length=10, choices=STATES, default="ACTIVE")
    created_at = models.DateTimeField(auto_now_add=True)   # se asigna al crear
    updated_at = models.DateTimeField(auto_now=True)       # se actualiza cada vez que se guarda
    deleted_at = models.DateTimeField(null=True, blank=True)  # opcional para borrado lógico

    class Meta:
        abstract = True  # no crea tabla, solo se hereda


# ----------------------------
#Usar modelo antiguo y cambiar nombres a ingles y agregar atributos nuevos como la organizacion 
# verbose name para debugear campos al ver la vista del admin en django 
# ----------------------------
class Category(BaseModel):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name
    
class Organization(BaseModel):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Organization"
        verbose_name_plural = "Organizations"

    def __str__(self):
        return f"company: {self.name}, email: {self.email}"


class Zone(BaseModel):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Zone"
        verbose_name_plural = "Zones"

    def __str__(self):
        return self.name


class Device(BaseModel):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE)
    max_usage = models.IntegerField()  # watts
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Device"
        verbose_name_plural = "Devices"

    def __str__(self):
        return self.name
    
class Measurement(BaseModel):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    usage = models.FloatField(default=0.0)

    class Meta:
        verbose_name = "Measurement"
        verbose_name_plural = "Measurements"

    def __str__(self):
        return f"{self.device} - {self.usage} KWh"
    
class Alert(BaseModel):
    LEVELS = [
        ("CRITICAL", "critical"),
        ("MID", "mid"),
        ("HIGH", "high"),
    ]
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    message = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    level = models.CharField(max_length=10, choices=LEVELS, default="mid")

    class Meta:
        verbose_name = "Alert"
        verbose_name_plural = "Alerts"

    def __str__(self):
        return f"Alert: ({self.level} - {self.device}: {self.message})"

    

    


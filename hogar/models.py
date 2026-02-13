from django.db import models

class Tintes_Marca(models.Model):
    tinte_marca_name = models.CharField(max_length=300)
    def __str__(self):
        return self.tinte_marca_name

class Igora(models.Model):
    igora_tono = models.CharField(max_length=100)
    igora_tono_name = models.CharField(max_length=200)
    tintes_marca = models.ForeignKey(Tintes_Marca, on_delete=models.CASCADE)
    lo_tengo = models.BooleanField(default=False) 

class Silky(models.Model):
    silky_tono = models.CharField(max_length=100)
    silky_tono_name = models.CharField(max_length=200)
    tintes_marca = models.ForeignKey(Tintes_Marca, on_delete=models.CASCADE)
    lo_tengo = models.BooleanField(default=False)  
class Americancolor(models.Model):
    americancolor_tono = models.CharField(max_length=100)
    americancolor_tono_name = models.CharField(max_length=200)
    tintes_marca = models.ForeignKey(Tintes_Marca, on_delete=models.CASCADE)
    lo_tengo = models.BooleanField(default=False)  
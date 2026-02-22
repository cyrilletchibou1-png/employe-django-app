from django.db import models

# Create your models here.
class Employe(models.Model):
    nom= models.CharField(max_length=100)
    email = models.EmailField( max_length=254)
    post = models.CharField( max_length=50)
    salaie= models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nom
# from django.db import models

# # Create your models here.
# class user(models.Model):
#     fullname=models.CharField(max_length=100)
#     email=models.EmailField(max_length=101)
#     username=models.CharField(max_length=100)
#     password=models.CharField(max_length=101)

# class products(models.Model):
#     products_name=models.CharField()
#     products_price=models.IntegerField()
#     products_image=models.ImageField(upload_to="image")


#     def __str__(self):
#         return self.products_name
# class Category(models.Model):
#     name = models.CharField(max_length=100)

#     def __str__(self):
#         return self.name



from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class new_products(models.Model):
    products_name = models.CharField(max_length=100)
    products_price = models.DecimalField(max_digits=10, decimal_places=2)
    products_image = models.ImageField(upload_to='new_products/')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='new_products'
    )

    def __str__(self):
        return self.products_name

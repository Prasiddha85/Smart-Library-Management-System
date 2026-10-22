from django.db import models

# Create your models here.
#Author
class Author(models.Model):
    name=models.CharField(max_length=150,verbose_name='Author_Name')

    def __str__(self):
        return self.name

    class Meta:
        db_table='author'


#Category
class Category(models.Model):
    name=models.CharField(max_length=150,verbose_name='Category_Name')

    def __str__(self):
        return self.name

    class Meta:
        db_table='category'


#Publisher
class Publisher(models.Model):
    name=models.CharField(max_length=150, verbose_name='Publisher_Name')

    def __str__(self):
        return self.name

    class Meta:
        db_table='publisher'


#Books
class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name='Book_Title')
    isbn = models.CharField(max_length=13,unique=True,null=True,blank=True)
    authors = models.ManyToManyField(Author, verbose_name='Authors_name')
    category = models.ManyToManyField(Category,verbose_name='Book_Genre')
    publisher = models.ForeignKey(Publisher,on_delete=models.SET_NULL,null=True,blank=True)
    publication_year = models.PositiveIntegerField(null=True,blank=True)
    description = models.TextField(blank=True)
    language = models.CharField(max_length=50, default='English')
    price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cover_image = models.ImageField(upload_to='book_covers/',blank=True,null=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table='book'
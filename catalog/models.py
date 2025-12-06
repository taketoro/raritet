from django.db import models

# Книга, Категория, Жанр, Автор, Издательство

# Издательство -> Книга (OneToMany)
# Автор -> Книга (OneToMany)
# Жанр <-> Книга (ManyToMany) 
# Категория <-> Книга (OneToMany) 

class Publisher(models.Model): # ИЗДАТЕЛЬСТВО
    name = models.CharField(max_length=150)
    founding_date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.founding_date})"

class Author(models.Model):
    first_name = models.CharField(max_length=250)
    last_name = models.CharField(max_length=250)
    middle_name = models.CharField(max_length=250, null=True, blank=True)
    father_name = models.CharField(max_length=250, null=True, blank=True)
    date_of_birth = models.DateField()
    date_of_death = models.DateField(null=True, blank=True)
    bigraphy = models.TextField(max_length=50000)
    
    def __str__(self):
        name = []
        names = [self.first_name, self.middle_name, self.last_name, self.father_name]

        for n in names:
            if n:
                name.append(n)
        
        result = f"{' '.join(name)} ({self.date_of_birth})"
        
        if self.date_of_death:
            result += f" - ({self.date_of_death})"
        
        return result 
    
class Genre(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name

class Book(models.Model):
    COVER_TYPES = (
        ('soft', 'Мягкая обложка'),
        ('hard', 'Твёрдая обложка')
    )

    name = models.CharField(max_length=255)
    price = models.PositiveIntegerField()
    description = models.TextField(max_length=2000)
    cover_type = models.CharField(choices=COVER_TYPES,max_length=16)
    release_date = models.DateField()
    page_count = models.PositiveIntegerField()

    # relations
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    gener = models.ManyToManyField(Genre)

    def _str_(self):
        return f"{self.name} ({self.release_date})"
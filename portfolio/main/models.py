from django.db import models

class Info(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    bio = models.TextField()
    title = models.TextField()
    img=models.ImageField(upload_to='img')

    def __str__(self):
        return f'{self.name} {self.age} {self.bio}'


class Education(models.Model):
    year = models.IntegerField()
    school = models.CharField(max_length=100)
    degree = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.year} {self.school} {self.degree}'


class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    tools = models.TextField()

    def __str__(self):
        return f'{self.title} {self.tools} {self.description}'


class skills(models.Model):
    skill = models.CharField(max_length=100)
    level = models.IntegerField()

    def __str__(self):
        return f'{self.level} {self.skill}'


class contacts(models.Model):
    facebook = models.CharField(max_length=100)
    email = models.EmailField()
    github = models.URLField()

    def __str__(self):
        return f'{self.facebook} {self.email} {self.github}'
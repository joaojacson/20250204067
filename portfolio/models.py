from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=150, default="Joao Jacson Albuquerque")
    headline = models.CharField(max_length=200, default="Web Developer & Estudante Enjeñaria")
    photo_url = models.TextField(blank=True)
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    short_bio = models.TextField(blank=True)
    birth_date = models.CharField(max_length=100, blank=True, default="09 Dezembru 2007")
    location = models.CharField(max_length=150, blank=True, default="Dili, Timor-Leste")
    email = models.EmailField(blank=True, default="joaojacsonalbuquerque@gmail.com")
    phone = models.CharField(max_length=50, blank=True, default="+670 73001765")
    bio_paragraph_1 = models.TextField(blank=True)
    bio_paragraph_2 = models.TextField(blank=True)

    def get_photo_src(self):
        if self.photo:
            return self.photo.url
        if self.photo_url:
            return self.photo_url.strip()
        return ""

    def __str__(self):
        return self.full_name


class Education(models.Model):
    period = models.CharField(max_length=100, default="2025 - Seidauk (Atual)")
    category_label = models.CharField(max_length=50, default="FORMASAUN")
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Skill(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.PositiveIntegerField(default=80)

    def __str__(self):
        return f"{self.name} ({self.percentage}%)"


class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    tech_stack = models.CharField(max_length=200, help_text="Contoh: PHP, MySQL, HTML, CSS")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    project_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def tech_list(self):
        return [item.strip() for item in self.tech_stack.split(',') if item.strip()]

    def __str__(self):
        return self.title


class Experience(models.Model):
    period = models.CharField(max_length=100)
    title = models.CharField(max_length=150)
    organization = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} - {self.organization}"


class ContactMessage(models.Model):
    visitor_name = models.CharField(max_length=150)
    visitor_email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} - {self.visitor_name}"
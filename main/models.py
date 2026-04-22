from django.db import models


class SiteSettings(models.Model):
    full_name = models.CharField(max_length=100, default='B.L Santhosh Sakthi')
    role = models.CharField(max_length=100, default='Full Stack Developer')
    email = models.EmailField(default='santhoshsakthi@email.com')
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, default='Tamil Nadu, India')
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    college = models.CharField(max_length=200, default='NMS S.Vellaichamy Nadar College')
    university = models.CharField(max_length=200, default='Madurai Kamaraj University')
    education = models.CharField(max_length=200, default='B.E / B.Tech — Computer Science')
    about_text_1 = models.TextField(default='A passionate Full Stack Developer from Tamil Nadu.')
    about_text_2 = models.TextField(blank=True)
    about_text_3 = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    graduating_year = models.CharField(max_length=10, default='2025')

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('language', 'Programming Language'),
        ('framework', 'Framework'),
        ('database', 'Database'),
        ('tool', 'Tool & DevOps'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='language')
    proficiency = models.IntegerField(default=80, help_text="Percentage 0-100")
    icon = models.CharField(max_length=10, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=300, help_text="Comma separated technologies")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    image_emoji = models.CharField(max_length=10, default='🚀')
    category = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',')]


class Experience(models.Model):
    TYPE_CHOICES = [('work', 'Work'), ('education', 'Education'), ('certification', 'Certification')]
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    exp_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='education')
    icon = models.CharField(max_length=10, default='🎓')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} @ {self.organization}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=300)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-sent_at']

    def __str__(self):
        return f"{self.name} — {self.subject}"
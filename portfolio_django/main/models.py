from django.db import models


class Project(models.Model):
    title = models.CharField("Nomi", max_length=150)
    description = models.TextField("Tavsif")
    image = models.ImageField("Rasm", upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(
        "Texnologiyalar", max_length=200, blank=True,
        help_text="Vergul bilan ajrating: HTML5, CSS3, JavaScript",
    )
    demo_url = models.URLField("Demo havola", blank=True)
    github_url = models.URLField("GitHub havola", blank=True)
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]


class Service(models.Model):
    title = models.CharField("Nomi", max_length=150)
    description = models.TextField("Tavsif")
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"

    def __str__(self):
        return self.title


class Contact(models.Model):
    name = models.CharField("Ism", max_length=100)
    email = models.EmailField("Email")
    message = models.TextField("Xabar")
    created_at = models.DateTimeField("Yuborilgan vaqt", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Xabar"
        verbose_name_plural = "Xabarlar"

    def __str__(self):
        return f"{self.name} ({self.email})"

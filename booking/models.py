from django.db import models


class Specialization(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Specialist(models.Model):
    MODE_ONLINE = "online"
    MODE_STACJONARNIE = "stacjonarnie"
    MODE_HYBRYDOWO = "hybrydowo"
    MODE_CHOICES = [
        (MODE_ONLINE, "Online"),
        (MODE_STACJONARNIE, "Stacjonarnie"),
        (MODE_HYBRYDOWO, "Hybrydowo"),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    bio = models.TextField(blank=True)
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default=MODE_ONLINE)
    price = models.PositiveIntegerField(default=180)
    specializations = models.ManyToManyField(
        Specialization, related_name="specialists", blank=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("free", "Wolny"),
        ("booked", "Zarezerwowany"),
        ("cancelled", "Odwołany"),
    ]

    specialist = models.ForeignKey(
        Specialist, on_delete=models.CASCADE, related_name="appointments"
    )
    starts_at = models.DateTimeField()
    patient_name = models.CharField(max_length=100, blank=True)
    patient_email = models.EmailField(blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="free")

    @property
    def is_free(self):
        return self.status == "free"

    def __str__(self):
        termin = self.starts_at.strftime("%Y-%m-%d %H:%M")
        return f"{self.specialist} – {termin} ({self.get_status_display()})"


class Review(models.Model):
    specialist = models.ForeignKey(
        Specialist, on_delete=models.CASCADE, related_name="reviews"
    )
    author_name = models.CharField(max_length=80)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.specialist} – {self.rating}/5 ({self.author_name})"

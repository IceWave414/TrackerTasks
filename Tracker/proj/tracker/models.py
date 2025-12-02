from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Tag(models.Model):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'name'], name='unique_tag_per_user')
        ]
    

class TimeHabit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    # диапазон дат, в котором привычка должна быть выполнена
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    # целевое время (сколько минут / сколько времени ты хочешь потратить)
    # Можно хранить в DurationField. Он хранит timedelta. :contentReference[oaicite:0]{index=0}
    target_duration = models.DurationField(null=True, blank=True)

    # поля чтобы фиксировать, когда привычка реально была завершена (дата завершения)
    completed_date = models.DateField(null=True, blank=True)

    # статус выполнения, если хочешь больше, чем булево (выполнено / не выполнено / частично)
    is_completed = models.BooleanField(default=False)

    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return f"{self.title} ({self.user})"


class GoalHabit(models.Model):
    STATUS_DONE = "done"
    STATUS_ALMOST = "almost"
    STATUS_NOT = "not"

    STATUS_CHOICES = [
        (STATUS_DONE, "Выполнено"),
        (STATUS_ALMOST, "Почти выполнено"),
        (STATUS_NOT, "Не выполнено"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    completed_date = models.DateField(null=True, blank=True)
    
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default=STATUS_NOT,  # или другой дефолт
    )

    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return f"{self.title} ({self.user})"
    

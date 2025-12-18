from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Category(models.Model):
    name = models.CharField("Название", max_length=120, unique=True)

    def __str__(self):
        return self.name


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "Не выполнено"
        DONE = "done", "Выполнено"

    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    deadline = models.DateField("Дедлайн", null=True, blank=True)

    status = models.CharField(
        "Статус", max_length=10, choices=Status.choices, default=Status.TODO
    )

    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="tasks"
    )

    assignee = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tasks"
    )

    def __str__(self):
        return self.title

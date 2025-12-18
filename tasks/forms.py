from django import forms
from datetime import date
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = (
            "title",
            "description",
            "deadline",
            "status",
            "category",
            "assignee",
        )

        labels = {
            "title": "Название",
            "description": "Описание",
            "deadline": "Дедлайн",
            "status": "Статус",
            "category": "Категория",
            "assignee": "Исполнитель",
        }

        widgets = {
            "deadline": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.instance.pk:
            self.fields["deadline"].initial = date.today()

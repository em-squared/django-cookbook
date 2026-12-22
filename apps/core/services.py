from django.db import transaction
from django.db.models import QuerySet

from .models import ExampleModel
from .forms import ExampleForm


def get_examples() -> QuerySet[ExampleModel]:
    return ExampleModel.objects.all()

def get_example(id: int) -> ExampleModel | None:
    try:
        return ExampleModel.objects.get(id=id)
    except ExampleModel.DoesNotExist:
        return None

@transaction.atomic
def create_example(form: ExampleForm) -> ExampleModel:
    example = ExampleModel.objects.create(name=form.cleaned_data['name'], description=form.cleaned_data['description'])
    return example

@transaction.atomic
def update_example(example: ExampleModel, form: ExampleForm) -> ExampleModel:
    example.name = form.cleaned_data['name']
    example.description = form.cleaned_data['description']
    example.save()
    return example

@transaction.atomic
def delete_example(example: ExampleModel) -> None:
    example.delete()
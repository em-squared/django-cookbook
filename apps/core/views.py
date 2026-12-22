from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _

from .forms import ExampleForm
from .htmx import htmx_no_content, is_htmx, render_dual
from .services import create_example, get_example, get_examples, update_example


def index(request: HttpRequest) -> HttpResponse:
    context = {
        'examples': get_examples(),
    }
    return render(request, 'core/index.html', context)


def example_list(request: HttpRequest) -> HttpResponse:
    context = {
        'examples': get_examples(),
    }
    return render(request, 'components/core/example_list.html', context)


def example_create(request: HttpRequest) -> HttpResponse:
    page_template = 'core/example_form.html'
    fragment_template = 'components/core/example_form.html'

    if request.method == 'POST':
        form = ExampleForm(request.POST)
        if form.is_valid():
            create_example(form)
            if is_htmx(request):
                return htmx_no_content('examplesChanged')
            messages.success(request, _('Example created successfully.'))
            return redirect(reverse('core:home'))
    else:
        form = ExampleForm()

    return render_dual(
        request,
        page_template=page_template,
        fragment_template=fragment_template,
        context={
            'form': form,
            'in_dialog': is_htmx(request),
            'form_title': _('Add example'),
            'example': None,
        },
    )


def example_update(request: HttpRequest, id: int) -> HttpResponse:
    page_template = 'core/example_form.html'
    fragment_template = 'components/core/example_form.html'

    example = get_example(id)
    if example is None:
        if is_htmx(request):
            return HttpResponse(status=404)
        messages.error(request, _('Example not found.'))
        return redirect(reverse('core:home'))

    if request.method == 'POST':
        form = ExampleForm(request.POST, instance=example)
        if form.is_valid():
            update_example(example, form)
            if is_htmx(request):
                return htmx_no_content('examplesChanged')
            messages.success(request, _('Example updated successfully.'))
            return redirect(reverse('core:home'))
    else:
        form = ExampleForm(instance=example)

    return render_dual(
        request,
        page_template=page_template,
        fragment_template=fragment_template,
        context={
            'form': form,
            'in_dialog': is_htmx(request),
            'form_title': _('Edit example'),
            'example': example,
        },
    )


def projects(request: HttpRequest) -> HttpResponse:
    return render(request, 'core/index.html')


def tasks(request: HttpRequest) -> HttpResponse:
    return render(request, 'core/index.html')


def reports(request: HttpRequest) -> HttpResponse:
    return render(request, 'core/index.html')
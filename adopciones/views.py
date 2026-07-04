from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Animal
from .forms import RegisterForm, AnimalForm


def index(request):
    recent = Animal.objects.order_by('-created_at')[:6]
    return render(request, 'index.html', {'recent': recent})


class AnimalListView(ListView):
    model = Animal
    template_name = 'animal_list.html'
    context_object_name = 'animals'
    paginate_by = 12

    def get_queryset(self):
        species = self.kwargs.get('species')
        qs = Animal.objects.order_by('-created_at')
        if species:
            qs = qs.filter(species=species)
        return qs


class AnimalDetailView(DetailView):
    model = Animal
    template_name = 'animal_detail.html'
    context_object_name = 'animal'


class OwnerTestMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.owner == self.request.user


class AnimalCreateView(LoginRequiredMixin, CreateView):
    model = Animal
    form_class = AnimalForm
    template_name = 'animal_form.html'
    success_url = reverse_lazy('my_posts')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class AnimalUpdateView(LoginRequiredMixin, OwnerTestMixin, UpdateView):
    model = Animal
    form_class = AnimalForm
    template_name = 'animal_form.html'


class AnimalDeleteView(LoginRequiredMixin, OwnerTestMixin, DeleteView):
    model = Animal
    template_name = 'animal_confirm_delete.html'
    success_url = reverse_lazy('home')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def my_posts(request):
    animals = Animal.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'my_posts.html', {'animals': animals})


@login_required
def profile(request):
    animals = Animal.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'profile.html', {
        'user_profile': request.user,
        'animals': animals,
        'total_animals': animals.count(),
    })

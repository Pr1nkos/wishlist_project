from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import Wish
from .forms import CustomUserCreationForm
from django.utils import timezone
from django.contrib import messages

@login_required
def wishlist(request):
    try:
        editing_wish = int(request.GET['edit'])
    except (KeyError, ValueError):
        editing_wish = None
    if request.method == 'POST' and not editing_wish:
        wish_text = request.POST.get('wish_text')
        if wish_text:
            Wish.objects.create(text=wish_text, user=request.user)
        return redirect('wishlist')
    wishes = Wish.objects.filter(user=request.user)
    return render(request, 
                  'wishes/wishlist.html', 
                  {'wishes': wishes,
                  'editing_wish': editing_wish
                  })

@login_required
@require_POST
def delete_wish(request, wish_id):
    wish = get_object_or_404(Wish, pk=wish_id, user=request.user)
    wish.delete()
    return redirect('wishlist')

@login_required
@require_POST
def edit_wish(request, wish_id):
    wish = get_object_or_404(Wish, pk=wish_id, user=request.user)
    wish_text = request.POST.get('wish_text')
    if wish_text:
        wish.text = wish_text
        wish.edited_at = timezone.now()
        wish.save()
    return redirect('wishlist')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Регистрация успешна! Теперь вы можете войти')
            return redirect('login')
        else:
            messages.error(request, 'Исправьте ошибки в форме.')
    else:
        form = CustomUserCreationForm()
    return render(request, 'wishes/register.html', {'form': form})

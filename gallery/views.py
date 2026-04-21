from django.shortcuts import render, get_object_or_404, redirect
from .models import PortfolioItem
from .forms import ContactForm

def home(request):
    featured = PortfolioItem.objects.filter(is_featured=True)
    return render(request, 'gallery/home.html', {'featured': featured})

def gallery_view(request):
    category = request.GET.get('category')

    if category in ['artwork', 'photography']:
        items = PortfolioItem.objects.filter(category=category).order_by('-date_created')
    else:
        items = PortfolioItem.objects.all().order_by('-date_created')

    return render(request, 'gallery/gallery.html', {
        'items': items,
        'selected_category': category
    })

def item_detail(request, pk):
    item = get_object_or_404(PortfolioItem, pk=pk)
    return render(request, 'gallery/item_detail.html', {'item': item})

def about(request):
    return render(request, 'gallery/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_success')
    else:
        form = ContactForm()
    return render(request, 'gallery/contact.html', {'form': form})

def contact_success(request):
    return render(request, 'gallery/contact_success.html')

def print_request(request, item_pk):
    item = get_object_or_404(PortfolioItem, pk=item_pk)
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.message = f"[PRINT REQUEST for '{item.title}'] {submission.message}"
            submission.save()
            return redirect('contact_success')
    else:
        form = ContactForm(initial={
            'message': f'I would like to request a print of "{item.title}". Please send pricing and details!'
        })
    return render(request, 'gallery/print_request.html', {'form': form, 'item': item})
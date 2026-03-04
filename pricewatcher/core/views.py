
from django.shortcuts import render

def home(request):
	return render(request, 'home.html')


from .models import Product
from .forms import ProductForm

def product_list(request):
	produtos = Product.objects.all().order_by('-criado_em')
	return render(request, 'product_list.html', {'produtos': produtos})

def product_detail(request, pk):
	return render(request, 'product_detail.html', {'pk': pk})

def product_form(request):
	if request.method == 'POST':
		form = ProductForm(request.POST)
		if form.is_valid():
			form.save()
			return render(request, 'product_form.html', {'form': ProductForm(), 'success': True})
	else:
		form = ProductForm()
	return render(request, 'product_form.html', {'form': form})

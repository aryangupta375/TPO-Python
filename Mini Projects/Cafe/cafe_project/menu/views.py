from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem, Order
from .forms import MenuItemForm, OrderForm, OrderStatusForm


# Dashboard: shows simple counts
def dashboard(request):
    total_items = MenuItem.objects.count()
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='Pending').count()
    return render(request, 'menu/dashboard.html', {
        'total_items': total_items,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
    })


# Show all menu items (with search)
def menu_list(request):
    query = request.GET.get('q', '')
    if query:
        items = MenuItem.objects.filter(name__icontains=query)
    else:
        items = MenuItem.objects.all()
    return render(request, 'menu/menu_list.html', {'items': items, 'query': query})


# Add a new menu item
def add_item(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm()
    return render(request, 'menu/add_item.html', {'form': form})


# Edit a menu item
def edit_item(request, id):
    item = get_object_or_404(MenuItem, id=id)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'menu/edit_item.html', {'form': form, 'item': item})


# Delete a menu item (asks for confirmation first)
def delete_item(request, id):
    item = get_object_or_404(MenuItem, id=id)
    if request.method == 'POST':
        item.delete()
        return redirect('menu_list')
    return render(request, 'menu/delete_item.html', {'item': item})


# Place a new order
def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            # total = item price x quantity
            order.total_price = order.menu_item.price * order.quantity
            order.save()
            return redirect('order_list')
    else:
        form = OrderForm()
    # show only available items in the dropdown
    form.fields['menu_item'].queryset = MenuItem.objects.filter(is_available=True)
    return render(request, 'menu/add_order.html', {'form': form})


# Show all orders
def order_list(request):
    orders = Order.objects.all().order_by('-id')
    return render(request, 'menu/order_list.html', {'orders': orders})


# Show one order in detail
def order_detail(request, id):
    order = get_object_or_404(Order, id=id)
    return render(request, 'menu/order_detail.html', {'order': order})


# Change the status of an order
def update_order(request, id):
    order = get_object_or_404(Order, id=id)
    if request.method == 'POST':
        form = OrderStatusForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderStatusForm(instance=order)
    return render(request, 'menu/update_order.html', {'form': form, 'order': order})
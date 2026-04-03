from django.shortcuts import render, redirect, get_object_or_404
from .models import Flock, EggProduction, FeedInventory
from .forms import EggProductionForm
from django.db.models import Sum

def dashboard(request):
    # 1. HANDLE FORM SUBMISSION (Saving new records)
    if request.method == 'POST':
        form = EggProductionForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect to the same page to clear the form and show new data
            return redirect('dashboard')
    else:
        form = EggProductionForm()

    # 2. CALCULATE STATISTICS (For your green cards)
    # Sum of current birds in all 'Active' flocks
    total_birds = Flock.objects.filter(status='Active').aggregate(Sum('current_quantity'))['current_quantity__sum'] or 0
    
    # Sum of all good eggs ever recorded
    total_eggs = EggProduction.objects.aggregate(Sum('quantity_good'))['quantity_good__sum'] or 0
    
    # 3. FETCH DATA FOR THE TABLES
    # Get the 10 most recent egg collection records to show in a list
    recent_records = EggProduction.objects.all().order_by('-collection_date')[:10]
    
    # Get all flocks to list them on the dashboard
    flocks = Flock.objects.all()

    # 4. SEND DATA TO HTML
    context = {
        'total_birds': total_birds,
        'total_eggs': total_eggs,
        'flocks': flocks,
        'recent_records': recent_records,
        'form': form,
    }
    return render(request, 'poultry_app/dashboard.html', context)

def update_egg_record(request, pk):
    # This function handles the editing of a specific record
    record = get_object_or_404(EggProduction, pk=pk)
    
    if request.method == 'POST':
        # 'instance=record' tells Django to update the existing row in Laragon
        form = EggProductionForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        # Pre-fill the form with the current data
        form = EggProductionForm(instance=record)
    
    return render(request, 'poultry_app/update_record.html', {'form': form, 'record': record})
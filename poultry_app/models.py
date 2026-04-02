from django.db import models

class Flock(models.Model):
    FLOCK_STATUS = [
        ('Active', 'Active'),
        ('Sold', 'Sold'),
        ('Depleted', 'Depleted'),
    ]
    name = models.CharField(max_length=100, help_text="e.g., Batch A - Layers")
    breed = models.CharField(max_length=100)
    acquisition_date = models.DateField()
    initial_quantity = models.PositiveIntegerField()
    current_quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=FLOCK_STATUS, default='Active')

    def __str__(self):
        return f"{self.name} ({self.breed})"

class FeedInventory(models.Model):
    feed_type = models.CharField(max_length=100, help_text="e.g., Starter Mash")
    total_stock_kg = models.DecimalField(max_digits=10, decimal_places=2)
    last_restocked = models.DateField(auto_now=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.feed_type} - {self.total_stock_kg}kg"

class EggProduction(models.Model):
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE, related_name='egg_records')
    collection_date = models.DateField()
    quantity_good = models.PositiveIntegerField()
    quantity_damaged = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.collection_date} - {self.flock.name}"
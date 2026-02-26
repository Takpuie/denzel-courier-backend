from django.db import models
from users.models import CustomUser

class Enterprise(models.Model):
    TIER_CHOICES = [
        ('growth', 'Growth (100-500/month)'),
        ('scale', 'Scale (500-2000/month)'),
        ('enterprise', 'Enterprise (2000+/month)'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]
    
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='enterprise',
        null=True,
        blank=True
    )
    company_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    # Company info
    employees = models.IntegerField(null=True, blank=True)
    monthly_shipments = models.IntegerField(default=0)
    
    # Tier & Pricing
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='growth')
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Management
    account_manager = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_enterprises',
        limit_choices_to={'role': 'admin'}
    )
    
    # Tracking
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_shipments = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Dates
    contract_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        # Auto-determine tier based on monthly shipments
        if self.monthly_shipments >= 2000:
            self.tier = 'enterprise'
            self.discount_percentage = 30
        elif self.monthly_shipments >= 500:
            self.tier = 'scale'
            self.discount_percentage = 25
        else:
            self.tier = 'growth'
            self.discount_percentage = 15
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.company_name} ({self.get_tier_display()})"
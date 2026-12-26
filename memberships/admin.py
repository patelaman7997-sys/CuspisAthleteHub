
from django.contrib import admin
from .models import MembershipPlan, Membership


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'duration_days',
        'price',
        'is_active',
        'created_at',
    )
    search_fields = ('name',)
    list_filter = ('is_active',)


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = (
        'athlete',
        'plan',
        'start_date',
        'end_date',
        'status',
        'payment_status',
    )
    search_fields = ('athlete__full_name', 'plan__name')
    list_filter = ('status', 'payment_status', 'plan')

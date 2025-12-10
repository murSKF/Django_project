from django.contrib import admin
from django.contrib.flatpages.admin import FlatPageAdmin 
from django.contrib.flatpages.models import FlatPage
from django.shortcuts import render
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.decorators import login_required

#Define a new FlatPageAdmin
class FlatPageAdmin(FlatPageAdmin):
    fieldsets = (
        (None, {'fields': ('url', 'title', 'content', 'sites')}),
        (_('Advanced options'), {
            'classes': ('collapse',),
            'fields': (
                'enable_comments',
                'registration_requierd',
                'template_name',
            ),
        }),
    )


    # Re-register FlatPageAdmin
    admin.site.unregister(FlatPage)
    admin.site.register(FlatPage, FlatPageAdmin)

    @login_required
    def contact_page(request):
        return render(request, 'flatpages/contact_page.html')
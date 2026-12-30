"""The Django admin carries the site's name."""

from django.contrib import admin

from apps.core.brand import brand_name

admin.site.site_header = brand_name()
admin.site.site_title = brand_name()

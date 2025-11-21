from django.contrib import admin

# Register your models here.
from .models import chaiVarity , ChaiReview , store , chaiRecipe

class chaiReviewInline(admin.TabularInline):
    model = ChaiReview
    extra = 2

class chaiVarityAdmin(admin.ModelAdmin):
    list_display = ('name' , 'type' , 'created_at') # Display fields in admin list view
    inlines = [chaiReviewInline]  #this will show reviews inline when viewing a chaiVarity

class storeAdmin(admin.ModelAdmin):
    list_display = ('name' , 'Location' , 'created_at')  # Display fields in admin list view for store
    filter_horizontal = ('chai_varities',)  # This will provide a better interface for many-to-many field for eg it will show a dual list box

class chaiRecipeAdmin(admin.ModelAdmin):
    list_display = ('chai' , 'ingredients' , 'instructions' , 'created_at')


# Registering models with admin site so that they can be managed via Django admin interface
admin.site.register(chaiVarity, chaiVarityAdmin)
admin.site.register(store, storeAdmin)
admin.site.register(chaiRecipe, chaiRecipeAdmin)
from django.contrib import admin
from django.contrib.auth.models import Group, User as AuthUser
from .models import *

# ==========================================
# 1. ADMIN DASHBOARD (Restricted Moderator)
# ==========================================
# Hide Users and Groups from the Admin dashboard
admin.site.unregister(Group)
admin.site.unregister(AuthUser)

class RestrictedTagInline(admin.TabularInline):
    model = Tag
    def has_add_permission(self, request, obj=None):
        return False

class RestrictedPostAdmin(admin.ModelAdmin):
    inlines =[RestrictedTagInline]
    list_display = ['title','author','date','status','section','main_post']
    list_editable =['status','section','main_post']
    search_fields = ['title','author','section']
    def has_add_permission(self, request):
        return False

class RestrictedCategoryAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

class RestrictedTagAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

admin.site.register(Category, RestrictedCategoryAdmin)
admin.site.register(Post, RestrictedPostAdmin)
admin.site.register(Tag, RestrictedTagAdmin)

class RestrictedContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'date_sent']
    def has_add_permission(self, request): return False
    def has_change_permission(self, request, obj=None): return False

admin.site.register(ContactMessage, RestrictedContactMessageAdmin)


# Map to custom login templates
admin.site.login_template = 'admin/admin_login.html'
admin.site.has_permission = lambda request: request.user.is_active and request.user.is_staff and request.user.is_superuser

# ==========================================
# 2. USER DASHBOARD (Full Access)
# ==========================================
from django.contrib.admin import AdminSite

class UserAdminSite(AdminSite):
    site_header = 'Django administration'
    site_title = 'Django site admin'
    index_title = 'Site administration'
    login_template = 'admin/user_login.html'

    def has_permission(self, request):
        return request.user.is_active and request.user.is_staff and not request.user.is_superuser

user_admin_site = UserAdminSite(name='user_admin')

class FullAccessMixin:
    def has_module_permission(self, request): return True
    def has_view_permission(self, request, obj=None): return True
    def has_add_permission(self, request): return True
    def has_change_permission(self, request, obj=None): return True
    def has_delete_permission(self, request, obj=None): return True

class TagTublerInline(admin.TabularInline):
    model = Tag
    def has_view_permission(self, request, obj=None): return True
    def has_add_permission(self, request, obj=None): return True
    def has_change_permission(self, request, obj=None): return True
    def has_delete_permission(self, request, obj=None): return True

class FullPostAdmin(FullAccessMixin, admin.ModelAdmin):
    inlines =[TagTublerInline]
    list_display = ['title','author','date','status','section','main_post']
    list_editable =['status','section','main_post']
    search_fields = ['title','author','section']

class FullCategoryAdmin(FullAccessMixin, admin.ModelAdmin): pass
class FullTagAdmin(FullAccessMixin, admin.ModelAdmin): pass
class FullAuthUserAdmin(FullAccessMixin, admin.ModelAdmin): pass
class FullGroupAdmin(FullAccessMixin, admin.ModelAdmin): pass

user_admin_site.register(AuthUser, FullAuthUserAdmin)
# user_admin_site.register(Group, FullGroupAdmin)
user_admin_site.register(Category, FullCategoryAdmin)
user_admin_site.register(Post, FullPostAdmin)
user_admin_site.register(Tag, FullTagAdmin)


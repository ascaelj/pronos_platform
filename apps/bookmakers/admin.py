# ─── apps/bookmakers/admin.py ─────────────────────────────────────────────────
from django.contrib import admin
from django.utils.html import format_html
from .models import Bookmaker, ClicAffilie


@admin.register(Bookmaker)
class BookmakerAdmin(admin.ModelAdmin):
    list_display = ['logo_preview', 'nom', 'bonus_montant', 'note_stars',
                    'fiabilite_bar', 'disponible_benin', 'actif', 'total_clics']
    list_filter = ['actif', 'disponible_benin', 'accepte_mobile_money']
    list_editable = ['actif', 'ordre']
    search_fields = ['nom']
    prepopulated_fields = {'slug': ('nom',)}
    ordering = ['ordre']

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:32px;border-radius:4px">', obj.logo.url)
        return '—'
    logo_preview.short_description = 'Logo'

    def note_stars(self, obj):
        filled = int(obj.note)
        return '⭐' * filled + f' ({obj.note})'
    note_stars.short_description = 'Note'

    def fiabilite_bar(self, obj):
        color = '#10b981' if obj.fiabilite >= 80 else '#f59e0b' if obj.fiabilite >= 60 else '#ef4444'
        return format_html(
            '<div style="width:100px;background:#1f2937;border-radius:4px;overflow:hidden">'
            '<div style="width:{}%;background:{};height:10px;border-radius:4px"></div>'
            '</div> {}%',
            obj.fiabilite, color, obj.fiabilite
        )
    fiabilite_bar.short_description = 'Fiabilité'

    def total_clics(self, obj):
        return obj.clics.count()
    total_clics.short_description = 'Clics affiliés'


@admin.register(ClicAffilie)
class ClicAffilieAdmin(admin.ModelAdmin):
    list_display = ['bookmaker', 'ip_address', 'created_at']
    list_filter = ['bookmaker']
    date_hierarchy = 'created_at'
    readonly_fields = ['bookmaker', 'ip_address', 'user_agent', 'created_at']


# ─── apps/blog/admin.py ───────────────────────────────────────────────────────
from django.contrib import admin
from apps.blog.models import Article, Categorie


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'couleur_preview', 'slug']
    prepopulated_fields = {'slug': ('nom',)}

    def couleur_preview(self, obj):
        from django.utils.html import format_html
        return format_html(
            '<span style="background:{};padding:4px 12px;border-radius:4px;color:white">{}</span>',
            obj.couleur, obj.couleur
        )
    couleur_preview.short_description = 'Couleur'


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['titre_court', 'auteur', 'categorie', 'statut_badge',
                    'en_vedette', 'vues', 'published_at']
    list_filter = ['statut', 'en_vedette', 'categorie']
    search_fields = ['titre', 'extrait']
    prepopulated_fields = {'slug': ('titre',)}
    date_hierarchy = 'published_at'
    list_editable = ['statut', 'en_vedette']
    readonly_fields = ['vues', 'slug']

    fieldsets = (
        ('Contenu', {'fields': ('titre', 'slug', 'extrait', 'contenu', 'image_principale')}),
        ('Classification', {'fields': ('auteur', 'categorie', 'tags')}),
        ('Publication', {'fields': ('statut', 'en_vedette', 'published_at', 'vues')}),
        ('SEO', {'fields': ('meta_titre', 'meta_description'), 'classes': ('collapse',)}),
    )

    def titre_court(self, obj):
        return obj.titre[:60] + '…' if len(obj.titre) > 60 else obj.titre
    titre_court.short_description = 'Titre'

    def statut_badge(self, obj):
        from django.utils.html import format_html
        colors = {'brouillon': '#6b7280', 'publie': '#10b981', 'archive': '#ef4444'}
        labels = {'brouillon': 'Brouillon', 'publie': 'Publié', 'archive': 'Archivé'}
        return format_html(
            '<span style="background:{};color:white;padding:2px 8px;border-radius:9999px;font-size:11px">{}</span>',
            colors.get(obj.statut, '#6b7280'), labels.get(obj.statut, obj.statut)
        )
    statut_badge.short_description = 'Statut'


# ─── apps/vip/admin.py ────────────────────────────────────────────────────────
from django.contrib import admin
from apps.vip.models import PlanAbonnement, Abonnement


@admin.register(PlanAbonnement)
class PlanAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prix', 'duree_jours', 'populaire', 'actif']
    list_editable = ['populaire', 'actif']


@admin.register(Abonnement)
class AbonnementAdmin(admin.ModelAdmin):
    list_display = ['user', 'plan', 'statut', 'methode_paiement', 'montant_paye', 'date_fin']
    list_filter = ['statut', 'methode_paiement', 'plan']
    search_fields = ['user__username', 'user__email', 'reference_paiement']
    date_hierarchy = 'date_debut'
    readonly_fields = ['date_debut']

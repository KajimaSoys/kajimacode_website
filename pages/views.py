from django.shortcuts import render
from .serializers import *
from rest_framework import viewsets

class NavbarViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about Navbar depending on the language
    """
    serializer_class = PagesNavbarSerializer
    queryset = Navbar.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class FooterViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about Footer depending on the language
    """
    serializer_class = PagesFooterSerializer
    queryset = Footer.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class CookieElementViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about CookieElement depending on the language
    """
    serializer_class = PagesCookieElementSerializer
    queryset = CookieElement.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class RateElementViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about RateElement depending on the language
    """
    serializer_class = PagesRateElementSerializer
    queryset = RateElement.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class MainPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about MainPage depending on the language
    """
    serializer_class = PagesMainPageSerializer
    queryset = MainPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class ProjectsPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about ProjectsPage depending on the language
    """
    serializer_class = PagesProjectsPageSerializer
    queryset = ProjectsPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class SkillsPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about SkillsPage depending on the language
    """
    serializer_class = PagesSkillsPageSerializer
    queryset = SkillsPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class AboutPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about AboutPage depending on the language
    """
    serializer_class = PagesAboutPageSerializer
    queryset = AboutPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class TermsPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about TermsPage depending on the language
    """
    serializer_class = PagesTermsPageSerializer
    queryset = TermsPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class PrivacyPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about PrivacyPage depending on the language
    """
    serializer_class = PagesPrivacyPageSerializer
    queryset = PrivacyPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset


class CookiesPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Api endpoint that returns information about CookiesPage depending on the language
    """
    serializer_class = PagesCookiesPageSerializer
    queryset = CookiesPage.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(language=language)
        return queryset

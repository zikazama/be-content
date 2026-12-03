from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Commitment, HeroContent, Program, Statistic
from .serializers import HealthResponseSerializer, LandingContentResponseSerializer


@extend_schema(
    summary='Health check content service',
    responses=HealthResponseSerializer,
    auth=[],
)
@api_view(['GET'])
def health(request):
    return Response({'service': 'be-content', 'status': 'ok'})


def serialize_hero(hero):
    if hero is None:
        return None
    return {
        'kicker': hero.kicker,
        'title': hero.title,
        'subtitle': hero.subtitle,
        'primaryCtaLabel': hero.primary_cta_label,
        'primaryCtaUrl': hero.primary_cta_url,
        'secondaryCtaLabel': hero.secondary_cta_label,
        'secondaryCtaUrl': hero.secondary_cta_url,
    }


@extend_schema(
    summary='Ambil konten landing page',
    description='Mengembalikan hero, statistik, program utama, dan komitmen layanan untuk landing page.',
    responses=LandingContentResponseSerializer,
    auth=[],
)
@api_view(['GET'])
def landing_content(request):
    hero = HeroContent.objects.filter(is_active=True).first()
    payload = {
        'hero': serialize_hero(hero),
        'statistics': [
            {
                'value': item.value,
                'label': item.label,
                'description': item.description,
            }
            for item in Statistic.objects.all()
        ],
        'programs': [
            {
                'title': item.title,
                'summary': item.summary,
                'icon': item.icon,
                'accent': item.accent,
            }
            for item in Program.objects.all()
        ],
        'commitments': [
            {'title': item.title, 'summary': item.summary}
            for item in Commitment.objects.all()
        ],
    }
    return Response(payload)

from drf_spectacular.utils import OpenApiExample, extend_schema
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Commitment, HeroContent, Program, Statistic
from .serializers import HealthResponseSerializer, LandingContentResponseSerializer

HEALTH_EXAMPLE = OpenApiExample(
    'Contoh response health',
    value={'service': 'be-content', 'status': 'ok'},
    response_only=True,
    status_codes=['200'],
)

LANDING_CONTENT_EXAMPLE = OpenApiExample(
    'Contoh response konten landing page',
    value={
        'hero': {
            'kicker': 'Portal layanan budaya Indonesia',
            'title': 'Merawat Budaya, Menghidupkan Masa Depan',
            'subtitle': 'Kanal informasi dan kolaborasi untuk pelindungan, pengembangan, pembinaan, dan pemanfaatan kebudayaan di seluruh Indonesia.',
            'primaryCtaLabel': 'Jelajahi Program',
            'primaryCtaUrl': '#program',
            'secondaryCtaLabel': 'Lihat Agenda',
            'secondaryCtaUrl': '#agenda',
        },
        'statistics': [
            {
                'value': '38',
                'label': 'provinsi terjangkau',
                'description': 'Jejaring kerja budaya nasional',
            },
            {
                'value': '1.200+',
                'label': 'komunitas binaan',
                'description': 'Kolaborasi lintas generasi',
            },
        ],
        'programs': [
            {
                'title': 'Pelindungan Warisan',
                'summary': 'Inventarisasi, konservasi, dan dokumentasi objek budaya agar tetap terjaga lintas generasi.',
                'icon': '◈',
                'accent': '#b45309',
            },
            {
                'title': 'Pengembangan Ekosistem',
                'summary': 'Penguatan kapasitas komunitas, pelaku budaya, museum, dan ruang kreatif daerah.',
                'icon': '✦',
                'accent': '#047857',
            },
        ],
        'commitments': [
            {
                'title': 'Terbuka',
                'summary': 'Informasi program dan agenda disajikan dengan bahasa yang mudah dipahami publik.',
            },
            {
                'title': 'Kolaboratif',
                'summary': 'Masyarakat, komunitas, pemerintah daerah, dan dunia usaha dapat ikut serta dalam pemajuan budaya.',
            },
        ],
    },
    response_only=True,
    status_codes=['200'],
)


@extend_schema(
    summary='Health check content service',
    description=(
        'Memeriksa apakah content service aktif.\n\n'
        'Contoh request:\n\n'
        '```http\n'
        'GET /api/content/health/ HTTP/1.1\n'
        'Host: localhost:8001\n'
        '```\n\n'
        'Endpoint publik ini tidak memiliki query parameter atau request body.'
    ),
    responses=HealthResponseSerializer,
    examples=[HEALTH_EXAMPLE],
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
    description=(
        'Mengembalikan hero, statistik, program utama, dan komitmen layanan untuk landing page.\n\n'
        'Contoh request:\n\n'
        '```http\n'
        'GET /api/content/home/ HTTP/1.1\n'
        'Host: localhost:8001\n'
        'Accept: application/json\n'
        '```\n\n'
        'Endpoint publik ini tidak memiliki query parameter atau request body.'
    ),
    responses=LandingContentResponseSerializer,
    examples=[LANDING_CONTENT_EXAMPLE],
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

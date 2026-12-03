from django.core.management.base import BaseCommand
from content.models import Commitment, HeroContent, Program, Statistic


class Command(BaseCommand):
    help = 'Mengisi data contoh landing page secara idempotent.'

    def handle(self, *args, **options):
        HeroContent.objects.update_or_create(
            title='Merawat Budaya, Menghidupkan Masa Depan',
            defaults={
                'kicker': 'Portal layanan budaya Indonesia',
                'subtitle': 'Kanal informasi dan kolaborasi untuk pelindungan, pengembangan, pembinaan, dan pemanfaatan kebudayaan di seluruh Indonesia.',
                'primary_cta_label': 'Jelajahi Program',
                'primary_cta_url': '#program',
                'secondary_cta_label': 'Lihat Agenda',
                'secondary_cta_url': '#agenda',
                'is_active': True,
            },
        )

        statistics = [
            ('38', 'provinsi terjangkau', 'Jejaring kerja budaya nasional'),
            ('1.200+', 'komunitas binaan', 'Kolaborasi lintas generasi'),
            ('350+', 'objek pemajuan', 'Tradisi, cagar budaya, dan kreativitas'),
            ('24/7', 'akses informasi', 'Layanan digital terpadu'),
        ]
        for order, (value, label, description) in enumerate(statistics, start=1):
            Statistic.objects.update_or_create(
                label=label,
                defaults={'value': value, 'description': description, 'order': order},
            )

        programs = [
            ('Pelindungan Warisan', 'Inventarisasi, konservasi, dan dokumentasi objek budaya agar tetap terjaga lintas generasi.', '◈', '#b45309'),
            ('Pengembangan Ekosistem', 'Penguatan kapasitas komunitas, pelaku budaya, museum, dan ruang kreatif daerah.', '✦', '#047857'),
            ('Pembinaan Talenta', 'Program edukasi, residensi, lokakarya, dan fasilitasi untuk seniman serta budayawan muda.', '●', '#7c3aed'),
            ('Pemanfaatan Digital', 'Digitalisasi arsip, kanal partisipasi publik, dan akses data budaya yang inklusif.', '▲', '#0369a1'),
        ]
        for order, (title, summary, icon, accent) in enumerate(programs, start=1):
            Program.objects.update_or_create(
                title=title,
                defaults={'summary': summary, 'icon': icon, 'accent': accent, 'order': order},
            )

        commitments = [
            ('Terbuka', 'Informasi program dan agenda disajikan dengan bahasa yang mudah dipahami publik.'),
            ('Kolaboratif', 'Masyarakat, komunitas, pemerintah daerah, dan dunia usaha dapat ikut serta dalam pemajuan budaya.'),
            ('Berkelanjutan', 'Setiap inisiatif diarahkan untuk menjaga kesinambungan pengetahuan, ruang, dan praktik budaya.'),
        ]
        for order, (title, summary) in enumerate(commitments, start=1):
            Commitment.objects.update_or_create(
                title=title,
                defaults={'summary': summary, 'order': order},
            )

        self.stdout.write(self.style.SUCCESS('Data content berhasil disiapkan.'))

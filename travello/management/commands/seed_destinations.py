from django.core.management.base import BaseCommand

from travello.models import Destination


SAMPLE_DESTINATIONS = [
    {
        'name': 'Goa',
        'desc': 'Beautiful beaches, vibrant nightlife, and Portuguese heritage. Perfect for beach lovers and party enthusiasts.',
        'price': 25000,
        'offer': True,
    },
    {
        'name': 'Kerala',
        'desc': "Serene backwaters, lush greenery, and houseboat experiences. Known as God's Own Country.",
        'price': 30000,
        'offer': False,
    },
    {
        'name': 'Rajasthan',
        'desc': 'Majestic palaces, forts, desert safaris, and rich culture. Experience royal India.',
        'price': 35000,
        'offer': True,
    },
    {
        'name': 'Himachal Pradesh',
        'desc': 'Snow-capped mountains, hill stations, and adventure sports. Perfect for nature lovers.',
        'price': 28000,
        'offer': False,
    },
    {
        'name': 'Kashmir',
        'desc': 'Paradise on Earth with Dal Lake, beautiful gardens, and snow-covered mountains.',
        'price': 40000,
        'offer': True,
    },
    {
        'name': 'Tamil Nadu',
        'desc': 'Ancient temples, beautiful beaches, and rich Dravidian culture.',
        'price': 22000,
        'offer': False,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with sample Indian travel destinations'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Delete existing destinations before seeding',
        )

    def handle(self, *args, **options):
        if options['clear']:
            deleted, _ = Destination.objects.all().delete()
            self.stdout.write(f'Removed {deleted} existing destination(s).')

        if Destination.objects.exists():
            self.stdout.write(
                self.style.WARNING(
                    'Destinations already exist. Use --clear to replace them.'
                )
            )
            return

        for item in SAMPLE_DESTINATIONS:
            Destination.objects.create(**item)

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully added {len(SAMPLE_DESTINATIONS)} destinations.'
            )
        )

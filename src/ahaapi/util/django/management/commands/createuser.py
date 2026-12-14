import logging

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

User = get_user_model()

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Create a regular user without superuser privileges.'

    def add_arguments(self, parser):
        # Required positional arguments
        parser.add_argument('username', type=str, help='Username for the new user')
        parser.add_argument('password', type=str, help='Password for the new user')
        
        # Optional keyword argument
        parser.add_argument(
            '--email',
            type=str,
            default='',
            help='Email address for the new user (optional)',
        )

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']
        email = options['email']

        # Check if the username already exists
        if User.objects.filter(username=username).exists():
            logger.warning(f'User "{username}" already exists.')
            # self.stdout.write(
            #     self.style.WARNING(f'User "{username}" already exists.')
            # )
            return

        # Create the regular user (automatically hashes the password)
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        logger.info(f'Successfully created user: "{username}"')
        
        # self.stdout.write(
        #     self.style.SUCCESS(f'Successfully created user: "{username}"')
        # )

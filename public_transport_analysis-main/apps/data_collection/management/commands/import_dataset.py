import os
from datetime import datetime
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from apps.data_collection.models import UploadedFile
from apps.data_preprocessing.processing import process_csv_data


class Command(BaseCommand):
    help = 'Import a local CSV dataset into the transport analytics system.'

    def add_arguments(self, parser):
        parser.add_argument(
            'csv_path',
            type=str,
            help='Local path to the CSV file to import.'
        )

    def handle(self, *args, **options):
        csv_path = options['csv_path']

        if not os.path.exists(csv_path):
            raise CommandError(f'File not found: {csv_path}')

        if not csv_path.lower().endswith('.csv'):
            raise CommandError('Only CSV files are supported.')

        upload_dir = os.path.join(settings.BASE_DIR, 'uploads')
        os.makedirs(upload_dir, exist_ok=True)

        destination_path = os.path.join(upload_dir, os.path.basename(csv_path))
        with open(csv_path, 'rb') as source_file, open(destination_path, 'wb') as dest_file:
            dest_file.write(source_file.read())

        uploaded_file = UploadedFile(
            filename=os.path.basename(destination_path),
            file_path=destination_path,
            uploaded_at=datetime.now(),
            status='pending'
        )
        uploaded_file.save()

        self.stdout.write(self.style.NOTICE(f'Processing CSV file: {destination_path}'))

        try:
            result = process_csv_data(destination_path)
            uploaded_file.total_records = result['total_records']
            uploaded_file.status = 'processed'
            uploaded_file.save()
            self.stdout.write(self.style.SUCCESS(
                f'Imported {result["total_records"]} records successfully. Skipped {result.get("skipped", 0)} rows.'
            ))
        except Exception as exc:
            uploaded_file.status = 'error'
            uploaded_file.error_message = str(exc)
            uploaded_file.save()
            raise CommandError(f'Import failed: {exc}')

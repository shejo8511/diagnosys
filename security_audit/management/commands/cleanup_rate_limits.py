from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from security_audit.models import RateLimitBucket


class Command(BaseCommand):
    help = "Delete expired operational rate-limit buckets in bounded batches."

    def add_arguments(self, parser):
        parser.add_argument("--batch-size", type=int, default=1000)
        parser.add_argument("--grace-minutes", type=int, default=5)
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args, **options):
        batch_size = options["batch_size"]
        grace_minutes = options["grace_minutes"]
        if batch_size <= 0 or grace_minutes < 0:
            raise CommandError("Batch size must be positive and grace non-negative.")
        cutoff = timezone.now() - timedelta(minutes=grace_minutes)
        queryset = RateLimitBucket.objects.filter(expires_at__lte=cutoff)
        if options["dry_run"]:
            self.stdout.write(f"Expired rate-limit buckets: {queryset.count()}")
            return
        deleted = 0
        while True:
            identifiers = list(
                queryset.order_by("pk").values_list("pk", flat=True)[:batch_size]
            )
            if not identifiers:
                break
            count, _ = RateLimitBucket.objects.filter(pk__in=identifiers).delete()
            deleted += count
        self.stdout.write(self.style.SUCCESS(f"Deleted rate-limit buckets: {deleted}"))

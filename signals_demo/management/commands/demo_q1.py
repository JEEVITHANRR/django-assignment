"""
Management command: demo_q1
===========================
Proves that Django signals are executed SYNCHRONOUSLY.

How it works:
  1. Print timestamp BEFORE saving a UserProfile.
  2. The post_save signal fires q1_synchronous_proof() which sleeps 2 seconds.
  3. Print timestamp AFTER the save() call returns.
  4. The elapsed time (~2 s) proves the signal blocked the caller.

Run:
  python manage.py demo_q1

Expected output:
  [CALLER] Before save – 14:00:00.000
  [SIGNAL Q1] Handler started  – sleeping 2 seconds …
  [SIGNAL Q1] Handler finished – 2 seconds elapsed.
  [CALLER] After  save – 14:00:02.012   ← ~2 s later  (PROOF of synchronous)
  [RESULT] Elapsed: 2.01 s  → Signals are SYNCHRONOUS (blocking).
"""

import time
from django.core.management.base import BaseCommand
from signals_demo.models import UserProfile


class Command(BaseCommand):
    help = 'Q1: Prove Django signals are synchronous'

    def handle(self, *args, **options):
        self.stdout.write("\n" + "=" * 60)
        self.stdout.write("  Q1 – Are Django signals synchronous or asynchronous?")
        self.stdout.write("=" * 60)

        # Record time before the save (which will trigger the signal)
        start = time.time()
        start_fmt = time.strftime('%H:%M:%S', time.localtime(start))
        self.stdout.write(f"\n[CALLER] Before save – {start_fmt}")

        # Saving triggers post_save → q1_synchronous_proof (sleeps 2 s)
        UserProfile.objects.create(
            username='sync_test_user',
            email='sync@example.com'
        )

        end = time.time()
        end_fmt = time.strftime('%H:%M:%S', time.localtime(end))
        elapsed = end - start

        self.stdout.write(f"[CALLER] After  save – {end_fmt}")
        self.stdout.write(
            f"\n[RESULT] Elapsed: {elapsed:.2f} s  "
            f"→ Signals are SYNCHRONOUS (blocking).\n"
        )

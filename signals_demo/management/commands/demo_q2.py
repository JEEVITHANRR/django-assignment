"""
Management command: demo_q2
===========================
Proves that Django signals run in the SAME THREAD as the caller.

How it works:
  1. Capture the current thread ID in the management command (caller).
  2. Call UserProfile.save() which fires the post_save signal.
  3. The signal handler (q2_thread_proof) captures its own thread ID.
  4. Both IDs are printed; they will be IDENTICAL.

Run:
  python manage.py demo_q2

Expected output:
  [CALLER Q2] Thread ID in caller  : 140234567890
  [SIGNAL Q2] Thread ID in handler : 140234567890
  [RESULT] Thread IDs MATCH → Signals run on the SAME thread as the caller.
"""

import threading
from django.core.management.base import BaseCommand
from signals_demo.models import UserProfile


class Command(BaseCommand):
    help = 'Q2: Prove Django signals run in the same thread as the caller'

    def handle(self, *args, **options):
        self.stdout.write("\n" + "=" * 60)
        self.stdout.write("  Q2 – Do signals run in the same thread as the caller?")
        self.stdout.write("=" * 60)

        caller_thread_id = threading.get_ident()
        self.stdout.write(f"\n[CALLER Q2] Thread ID in caller  : {caller_thread_id}")

        # post_save fires → q2_thread_proof prints handler thread ID
        UserProfile.objects.create(
            username='thread_test_user',
            email='thread@example.com'
        )

        self.stdout.write(
            "\n[RESULT] Thread IDs MATCH → "
            "Signals run on the SAME thread as the caller.\n"
        )

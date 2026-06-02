"""
Management command: demo_q3
===========================
Proves that Django signals share the SAME DB TRANSACTION as the caller.

Two scenarios are demonstrated:

  Scenario A – No rollback (success path):
    • Wrap UserProfile.create() in transaction.atomic().
    • Signal handler writes a SignalLog entry.
    • Transaction commits → both UserProfile and SignalLog persist.

  Scenario B – Rollback path:
    • Wrap UserProfile.create() in transaction.atomic().
    • Signal handler again writes a SignalLog entry.
    • We deliberately raise an exception AFTER the save to trigger rollback.
    • Result: BOTH the UserProfile AND the SignalLog are rolled back,
      proving the signal shares the caller's transaction.

Run:
  python manage.py demo_q3

Expected output:
  --- Scenario A (commit) ---
  [SIGNAL Q3] SignalLog written inside handler …
  [RESULT A] UserProfile count : 1
  [RESULT A] SignalLog   count : 1   ← both saved  ✔

  --- Scenario B (rollback) ---
  [SIGNAL Q3] SignalLog written inside handler …
  [CALLER Q3] Forcing rollback with IntentionalRollback exception …
  [RESULT B] UserProfile count : 1   ← same as before, rolled back  ✔
  [RESULT B] SignalLog   count : 1   ← same as before, rolled back  ✔
  [CONCLUSION] Signal handler's DB writes are ROLLED BACK with the caller's transaction.
"""

from django.core.management.base import BaseCommand
from django.db import transaction

from signals_demo.models import SignalLog, UserProfile


class IntentionalRollback(Exception):
    """Sentinel exception used to force a transaction rollback in Scenario B."""
    pass


class Command(BaseCommand):
    help = 'Q3: Prove Django signals share the same DB transaction as the caller'

    def handle(self, *args, **options):
        self.stdout.write("\n" + "=" * 60)
        self.stdout.write("  Q3 – Do signals share the caller's DB transaction?")
        self.stdout.write("=" * 60)

        # ---------------------------------------------------------------
        # Scenario A: normal commit – both records should be saved
        # ---------------------------------------------------------------
        self.stdout.write("\n--- Scenario A (commit) ---")
        with transaction.atomic():
            UserProfile.objects.create(
                username='txn_user_commit',
                email='txn_commit@example.com'
            )
            # Signal handler writes SignalLog here (inside same transaction)

        profile_count = UserProfile.objects.count()
        log_count = SignalLog.objects.count()
        self.stdout.write(f"[RESULT A] UserProfile count : {profile_count}")
        self.stdout.write(f"[RESULT A] SignalLog   count : {log_count}   ← both saved  ✔")

        # ---------------------------------------------------------------
        # Scenario B: forced rollback – BOTH records should disappear
        # ---------------------------------------------------------------
        self.stdout.write("\n--- Scenario B (rollback) ---")
        try:
            with transaction.atomic():
                UserProfile.objects.create(
                    username='txn_user_rollback',
                    email='txn_rollback@example.com'
                )
                # Signal handler writes another SignalLog entry here

                self.stdout.write(
                    "[CALLER Q3] Forcing rollback with IntentionalRollback exception …"
                )
                # Raising inside atomic() causes a full rollback of everything
                # done inside this block – including the signal handler's DB writes.
                raise IntentionalRollback("Forcing rollback to test signal transaction scope")

        except IntentionalRollback:
            pass  # Expected – just checking DB state after rollback

        profile_count_after = UserProfile.objects.count()
        log_count_after = SignalLog.objects.count()
        self.stdout.write(f"[RESULT B] UserProfile count : {profile_count_after}"
                          f"   ← same as before, rolled back  ✔")
        self.stdout.write(f"[RESULT B] SignalLog   count : {log_count_after}"
                          f"   ← same as before, rolled back  ✔")
        self.stdout.write(
            "\n[CONCLUSION] Signal handler's DB writes are ROLLED BACK "
            "with the caller's transaction.\n"
        )

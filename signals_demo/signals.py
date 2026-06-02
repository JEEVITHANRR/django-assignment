"""
signals.py
==========
Contains all signal handlers for the three questions:

  Q1 – Proves signals are SYNCHRONOUS (blocking).
  Q2 – Proves signals run in the SAME THREAD as the caller.
  Q3 – Proves signals share the SAME DB TRANSACTION as the caller.
"""

import threading
import time

from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import SignalLog, UserProfile


# ---------------------------------------------------------------------------
# Q1 – Synchronous execution proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=UserProfile)
def q1_synchronous_proof(sender, instance, created, **kwargs):
    """
    This handler deliberately sleeps for 2 seconds.
    If signals were async the caller would return immediately.
    Because signals are SYNCHRONOUS, the caller is BLOCKED until
    this handler finishes.
    """
    if created:
        print(f"\n[SIGNAL Q1] Handler started  – sleeping 2 seconds …")
        time.sleep(2)          # Simulate a slow operation
        print(f"[SIGNAL Q1] Handler finished – 2 seconds elapsed.\n")


# ---------------------------------------------------------------------------
# Q2 – Same-thread proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=UserProfile)
def q2_thread_proof(sender, instance, created, **kwargs):
    """
    Captures the thread ID inside the signal handler and prints it.
    The management command (demo_q2) also prints the caller's thread ID.
    Both IDs will be IDENTICAL, proving the handler runs on the same thread.
    """
    if created:
        signal_thread_id = threading.get_ident()
        print(f"[SIGNAL Q2] Thread ID inside handler : {signal_thread_id}")


# ---------------------------------------------------------------------------
# Q3 – Same DB transaction proof
# ---------------------------------------------------------------------------
@receiver(post_save, sender=UserProfile)
def q3_transaction_proof(sender, instance, created, **kwargs):
    """
    Writes a SignalLog entry from inside the signal handler.
    When the *caller* wraps its save() in transaction.atomic() and then
    raises an exception to force a rollback, this log entry is rolled back
    too – proving the handler shares the caller's transaction.
    """
    if created:
        SignalLog.objects.create(
            message=f"[SIGNAL Q3] Log created for UserProfile pk={instance.pk}"
        )
        print(f"[SIGNAL Q3] SignalLog written inside handler "
              f"(will be rolled back if caller rolls back).")

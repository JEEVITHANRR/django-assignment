from django.db import models


class UserProfile(models.Model):
    """
    Simple model used to demonstrate Django signal behavior.
    We hook into post_save / pre_save signals on this model.
    """
    username = models.CharField(max_length=100)
    email = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

    class Meta:
        app_label = 'signals_demo'


class SignalLog(models.Model):
    """
    Used for Question 3: we write a log entry inside a signal handler
    to prove whether the handler participates in the caller's transaction.
    """
    message = models.CharField(max_length=500)
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message

    class Meta:
        app_label = 'signals_demo'

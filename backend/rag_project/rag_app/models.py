from django.db import models

class Document(models.Model):
    content = models.TextField()
    embedding = models.JSONField()

class QueryCache(models.Model):
    query = models.TextField()
    embedding = models.JSONField()  
    answer = models.TextField()

class QueryLog(models.Model):
    query = models.TextField()
    cache_hit = models.BooleanField()
    response_time_ms = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
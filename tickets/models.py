from django.db import models

# Create your models here.
from django.contrib.auth import get_user_model
from core.models import Timestampmodels



User=get_user_model()

class Ticket(Timestampmodels):
    STATUS_CHOICES=(
        ("TODO",'To Do'),
        ("IN_PROGRESS",'In Progress'),
        ("DONE",'Done'),
    )

    title=models.CharField(max_length=255)
    description=models.TextField(blank=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='TODO')

    creator=models.ForeignKey(User,on_delete=models.CASCADE,related_name='created_tickets')
    assignee=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='assignee_tickets')

    def __str__(self):
        return f"{self.title}-{self.status}"

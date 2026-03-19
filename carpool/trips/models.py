from django.db import models
from django.contrib.auth.models import User
from network.models import Node

class Trip(models.Model):

    driver = models.ForeignKey(User, on_delete=models.CASCADE)

    start_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="trip_start")

    end_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="trip_end")

    current_node = models.ForeignKey(Node, on_delete=models.SET_NULL, null=True, blank=True)

    max_passengers = models.IntegerField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Trip by {self.driver} from {self.start_node} to {self.end_node}"
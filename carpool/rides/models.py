from django.db import models
from django.contrib.auth.models import User 
from network.models import Node 
from trips.models import Trip

class RideRequest(models.Model):

    passenger = models.ForeignKey(User, on_delete=models.CASCADE)

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, null=True, blank=True)

    pickup_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="pickup")

    drop_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="drop")

    status = models.CharField(max_length=20, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.passenger} from {self.pickup_node} to {self.drop_node}"
    
    def save(self, *args, **kwargs):
        if not self.trip:
            matched_trip = match_trip(self.pickup_node, self.drop_node)
            if matched_trip:
                self.trip = matched_trip
                self.status = "matched"

            super().save(*args, **kwargs)    

def match_trip(pickup, drop):
    from trip.models import Trip

    trip = Trip.objects.filter(is_active=True)

    for trip in trips:
        if trip.start_node == pickup and trip.end_node == drop:
            return trip

    return None     
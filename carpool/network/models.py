from django.db import models

class Node(models.Model):
    name = models.CharField(max_length=100)

    def _str_(self):
        return self.name 

class Edge(models.Model):
    from_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="from_nod")
    to_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name="to_nod")

    def _str_(self):
        return f"{self.from_node} to {self.to_node}"
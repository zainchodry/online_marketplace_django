from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message
from django.contrib.auth.models import User
from django.db.models import Q
from django.db import models



@login_required
def room(request, username):
    other = User.objects.get(username=username)
    if request.method == "POST":
        content = request.POST.get("message")
        if content:
            Message.objects.create(sender=request.user, recipient=other, content=content)
            return redirect("chat:room", username=username)
    messages = Message.objects.filter(
        (models.Q(sender=request.user) & models.Q(recipient=other)) |
        (models.Q(sender=other) & models.Q(recipient=request.user))
    ).order_by("created_at")
    return render(request, "room.html", {"other":other, "messages":messages})

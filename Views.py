from django.shortcuts import render
import random

def home(request):
    result = ""
    if request.method == 'POST':
        name = request.POST.get('name')
        topic = request.POST.get('topic')
        mood = request.POST.get('mood')

        templates = [
            f"Hello {name}, today we will talk about {topic}. It is really {mood} to learn this.",
            f"Hi {name}! {topic} is an amazing topic. Learning it feels {mood} and exciting.",
            f"Dear {name}, {topic} is very important in today's world. It makes us feel {mood}.",
        ]
        result = random.choice(templates)
    return render(request, 'index.html', {'result': result})

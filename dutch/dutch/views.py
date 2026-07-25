from django.http import HttpResponse
from django.shortcuts import render

def home(request):

    data = {
        'title': 'Django Framework',
        'user_name': "John Doe",
        "logged_in": True,
        "languages": ["Python", "Java", "JavaScript", "PHP", "C#"]
    }

    return render(request, 'index.html',data)

def about(request):
    return HttpResponse("About page")

def submitForm(request):
    if request.method == 'POST':
        data = {
            'user_name': request.POST.get('user_name'),
            'email': request.POST.get('email'),
            'age': request.POST.get('age'),
            'class10_percentage': request.POST.get('class10_percentage'),
            'class12_percentage': request.POST.get('class12_percentage'),
            'ug_course': request.POST.get('ug_course'),
            'ug_percentage': request.POST.get('ug_percentage'),
            'pg_course': request.POST.get('pg_course'),
            'pg_percentage': request.POST.get('pg_percentage'),
            'languages': request.POST.getlist('languages'),
            'experience': request.POST.get('experience'),
        }
        return render(request, 'form_success.html', data)

    return render(request, 'form.html')

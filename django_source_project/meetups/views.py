from django.shortcuts import render, redirect
from django.http import HttpResponse

from meetups.forms import RegistrationForm
from .models import Meetup, Participant

# shared variables
# meetups = [
#         {
#             'title': 'First Meetup',
#             'location': 'Beijing',
#             'description': 'This is the first meetup in Beijing.',
#             'slug': 'first-meetup'
#         },
#         {
#             'title': 'Second Meetup',
#             'location': 'Shanghai',
#             'description': 'This is the second meetup in Shanghai.',
#             'slug': 'second-meetup'
#         }
#     ]
# Create your views here.
def index(request):
    meetups = Meetup.objects.all()
    # return HttpResponse("Hello, World!")
    return render(request, 'meetups/index.html',{
        # 'show_meetups': True,
        'meetups': meetups
    })

def meetup_details(request, meetup_slug):
    try:
    # selected_meetup = next((meetup for meetup in meetups if meetup['slug'] == meetup_slug), None)
        selected_meetup = Meetup.objects.get(slug=meetup_slug)
        if request.method == 'GET':
            
            registration_form = RegistrationForm()
            
        else:
            registration_form = RegistrationForm(request.POST)
            if registration_form.is_valid():
                user_email = registration_form.cleaned_data['email']
                participants, _ = Participant.objects.get_or_create(email=user_email)  # _ is used to ignore the second return value which indicates whether the object was created or not
                selected_meetup.participants.add(participants)
                return redirect('confirm-registration', meetup_slug=meetup_slug)

        return render(request, 'meetups/meetup-details.html', {
                        'meetup_found': True,
                        'registration_form': registration_form,
                        # 'meetup_title': selected_meetup.title,
                        # 'meetup_location': selected_meetup.location,
                        # 'meetup_description': selected_meetup.description,
                        'meetup': selected_meetup
                    })
    except Exception as e:
        print(e)
        return render(request, 'meetups/meetup-details.html', {
        'meetup_title': 'Meetup not found',
        'meetup_location': '',
        'meetup_description': ''
        })

def confirm_registration(request, meetup_slug):
    meetup = Meetup.objects.get(slug=meetup_slug)
    return render(request, 'meetups/registration-success.html', {
        'organizer_email': meetup.organizer_email,
    })
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required #This is used for checking whether the user is logged in or not.
from django.http import HttpResponse
from django.contrib.auth import authenticate, login , logout
from django.db.models import Q #This is used for performing complex queries into our Database
from .models import Room , TOPIC, Message
from .forms import RoomForm
from django.core.exceptions import ObjectDoesNotExist #This is used to catch the error when the object is not found.
from django.contrib.auth.forms import UserCreationForm





"""rooms  = [
    {'id':1, "name": "lets learn python"},
    {'id':2, "name": "lets sleep"},
    {'id':3, "name": "python 3.5"},
    {'id':4, "name": "vechile"},
]"""


#Here we are taking all of the room's object 
def home(request):
    q = request.GET.get('q') if request.GET.get('q') != None else ''
    rooms = Room.objects.filter(Q(topic__name__icontains=q)
                                | Q(room_name__icontains=q)
                                | Q(description__icontains=q)) #Note:- The ROOM is the main Table here.
    #Here it assumes that the topic is the forign key here.
    ##If we don't use the icontains here then wouldn't  return any of the rooms. Also, an empty string is the subset of any string.
    rooms_count = rooms.count()
    topics = TOPIC.objects.all()
    room_messages = Message.objects.filter(Q(room__topic__name__icontains=q)).order_by('-created') #Here, we used the room__topic__name__ bcz the message is not directly connected to the topic model & so with it's name column.
    context = {'rooms':rooms,'topics':topics, 'rooms_count':rooms_count, 'room_messages':room_messages}
    return render(request, 'base/home.html', context) # Here we have the acces to the rooms list that we have ceated.

def room(request, pk):
    room = Room.objects.get(id=pk)
    room_messages = room.message_set.all().order_by('-created') #It fetches all messages that belong to a specific room from the database.
    participents = room.participents.all()#To get/fetch all of the participants
    
    if request.method == 'POST': 
        if request.user.is_authenticated:
            room_messages = Message.objects.create(
                user = request.user,
                room = room,
                body = request.POST.get('body')
            )
            room.participents.add(request.user) #To add the (requested)user to the participants list.
            return redirect('room', pk=room.id)
        else:
            return redirect('login')
    context = {'room':room, 'room_messages':room_messages,'participants':participents} #For passing the room into the template[HTML] with the variable name room.
    return render(request, 'base/room.html', context) #Now, the room is dynamic even  for in HTML.


@login_required(login_url='login')
# Create your views here.
def createRoom(request):
    form = RoomForm()
    if request.method == 'POST': #Checks if the request is a POST request (form submission)
        ##This means after the form submission.
        form = RoomForm(request.POST) #to get the "SUBMITTED" data from the form
        if form.is_valid(): ##If the form is all good.
            room= form.save(commit=False) #To save the form, but not commit it to the database yet.
            room.host = request.user
            room.save()
            return redirect('home') #Redirects to the home page
    context = {'form':form}
    return render(request, 'base/room_form.html',context) ##This is needed to render the form


@login_required(login_url='login')
def updateRoom(request,pk):
    room  = Room.objects.get(id=pk) #This will get all of the elements by their ids.
    form  = RoomForm(instance=room) ##To make the it fill it with that specific room's data.
    if  request.user != room.host: ##If the user is not the host of the room.
        return HttpResponse("You are not allowed here")
    if request.method == 'POST': ##if u posted sometng.
        form = RoomForm(request.POST, instance=room) ##Do not create a new form for this.
    if form.is_valid():
        form.save()
        return redirect('home') #Redirects to the home page
    context = {'form':form} #To pass that form into that roo_form template with form name.
    return render(request, 'base/room_form.html', {'form':form}) #Here basically the form will be that specific.


@login_required(login_url='login')
def deleteRoom(request,pk):
    room = Room.objects.get(id=pk)
    form  = RoomForm(instance=room)
    ##After, the delete button is pressed-----
    if  request.user != room.host: ##If the user is not the host of the room.
        return HttpResponse("You are not allowed here")
    if request.method == 'POST': #To check if the user selected the SUBMIT button.
        room.delete() #Delete it if that is posted.
        return redirect('home') #Redirects to the home page
    context = {'obj':room}
    return render(request, 'base/delete.html',context)




@login_required(login_url='login')
def DeleteMessage(request,pk):
    message = Message.objects.get(id=pk) #To get the required message.(From that ID)
    room = message.room #To get the room of that message.
    ##After, the delete button is pressed-----
    if  request.user != message.user: ##If the user is not the host of the room.
        return HttpResponse("You are not allowed here")
    if request.method == 'POST': #To check if the user selected the SUBMIT button.
        message.delete() #Delete it if that is posted.
        return redirect('room', pk=room.id)#Redirects to the home page
    context = {'obj':message}
    return render(request, 'base/delete.html',context)





def authenticate(email, password):  # Function to authenticate a user with email and password
    try:
        user = User.objects.get(email=email)  # Fetch the user object from the database using the provided email
        if user.check_password(password):  # Check if the provided password matches the user's stored password
            return user  # If password matches, return the user object
        return None  # If password is incorrect, return None
    except ObjectDoesNotExist:  # If no user exists with the given email
        return None  # Return None indicating authentication failed

def loginPage(request):
    if request.user.is_authenticated:
        return redirect('home')


    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, '*Invalid Login credentials')
            return redirect('login')

    return render(request, 'base/login_page.html')


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def CreateAccount(request):
    # Initialize variables to store form data
    form_data = {
        'name': '',
        'email': '',
        'password': ''
    }

    if request.method == 'POST':
        # Update form_data with POST values
        form_data = {
            'name': request.POST.get('name'),
            'email': request.POST.get('email'),
            'password': request.POST.get('password')
        }

        name = form_data['name']
        email = form_data['email']
        password = form_data['password']

        if User.objects.filter(username=name).exists():
            messages.error(request, 'Username already exists.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
        else:
            user = User.objects.create_user(username=name, email=email, password=password)
            messages.success(request, 'Account created successfully.')
            print("Account created:", user.email,"name: ",user.username, user.password)
            return redirect('login')  # Redirect to login page

    # Pass form_data to the template (prefills fields on error)
    return render(request, 'base/create_account.html', {'form_data': form_data})


def LogoutPage(request):
    logout(request) #This is goona delete the sesson token for a specific user.
    return redirect('home')


def profile_page(request,pk):
    user = User.objects.get(id=pk) #To get the selected user.
    topics = TOPIC.objects.all()#To get all the topics.
    rooms = user.room_set.all() #To get all the rooms that a specific user has created.
    room_messages = user.message_set.all() #To get all the messages that the user has sent.
    context = {'user':user, 'rooms':rooms, 'room_messages':room_messages, 'room_messages':room_messages, 'topics':topics}
    return render(request, 'base/profile.html', context)
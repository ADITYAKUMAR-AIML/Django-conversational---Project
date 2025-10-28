from django.db import models
from django.contrib.auth.models import User #"""This is used to import the user model. (BUILT IN MODEL)""""







class TOPIC(models.Model):
    name = models.CharField(max_length=200)


    def __str__(self): #This is used for creating a needed object instance
        return self.name
    

#Since, the different models are connected together by a foreign key. We got the accesses of them all by one.

# Create your models here.
class Room(models.Model): # This exactly follows the general pythonic structure.
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)###I.E. THAT'S OKAY EVEN IF THAT'S NULL but it's shouldn't get deleted by cascading.
    topic = models.ForeignKey(TOPIC, on_delete=models.SET_NULL, null=True)
    """HERE we are excplicitly defining the fields of our model. """
    room_name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True) # No error if leaved blanked or null
    updated = models.DateTimeField(auto_now=True) 
    created = models.DateTimeField(auto_now_add=True) #Just take the snapshot of the damn! time.
    participents = models.ManyToManyField(User,related_name="participents", blank=True) #This indicates that even if the participents fields are blank (for a room) then that's good.

    def __str__(self): #This is used for creating a needed object instance
        return self.name #To get shown into the django's admin panel.
#"By default, it will show the name of the class."
    class Meta:
        ordering = ['-created'] ##Here the - represents the Descending.
        #Also, without it the order will be Ascending.

class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE) ##Connect this table with the FK of the room table.
    user = models.ForeignKey(User, on_delete=models.CASCADE) ##Connect this table with the FK of the user table.
    #This is needed  to attack the messages table to the rooms table.
    ##Or we could do SET_NULL for not deleting the specific messages table.
    body = models.TextField() #Unlimited if we don't specify the end pt.
    updated = models.DateTimeField(auto_now=True) 
    created = models.DateTimeField(auto_now_add=True)#One-time snapshot

    def __str__(self): #This is used for creating a needed object instance
        return self.body[:50] #To get shown into the django's admin panel (Only the first fifty charectors).
    

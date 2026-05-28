from django.shortcuts import render

# Create your views here.

def index(request):

    
    Data = [
    {
    "userId": 1,
    "id": 1,
    "title": "are or make repel provide blinded except option reprehend",
    "body": "because and undertakes\ntakes upon the objections that follow expeditiously and when\nreprehends the annoyances as which all\nour things are but are things happen to the architect"
  },
  {
    "userId": 1,
    "id": 2,
    "title": "who is being",
    "body": "is things in time of life\nsegui are nothing reprehensible pain blessed those pains neither\nflee flattery pleasure further or nothing annoyance as rejecting\nwho open not debts we can who neither unless nothing"
  },
  {
    "userId": 1,
    "id": 3,
    "title": "she repels troubles as if she were an exercise, who is she or",
    "body": "and just but what right\npleasure blinded all choosing or to\npleasure pains or accusing who is born\nmoles further his hatred and work and wants or"
  },
  {
    "userId": 1,
    "id": 4,
    "title": "he is blind",
    "body": "any and often rejecting pleasure to obtain\nis love but assuming provide things blame\nwho here benefits do not know the thing is held pain and pain itself right\nwho are pleasure things there want"
  },
  {
    "userId": 1,
    "id": 5,
    "title": "they don't know what they hate",
    "body": "repudiation seeks forgiveness but\nothers or flees is but but is\npleasure all we can be pleasures who\nor is held by pain nor"
  }]



    return render(request,'index.html',{'data':Data})


def about(request):
    print(request.GET),
    return render(request, 'index.html', {'id':request.GET})

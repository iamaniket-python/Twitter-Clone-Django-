from django.shortcuts import get_object_or_404, redirect, render
from .models import Tweet
from .forms import XForm

# Home page
def index(request):
    return render(request, 'index.html')


# List tweets
def X_list(request):
    tweets = Tweet.objects.all().order_by("-created_at")

    return render(request, "X_list.html", {'tweets': tweets})


# Create tweet
def X_create(request):
    if request.method == "POST":
        form = XForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect("X_list")
    else:
        form = XForm()
    return render(request, "X_form.html", {'form': form})


# Edit tweet
def X_edit(request, X_id):
    tweet = get_object_or_404(Tweet, pk=X_id, user=request.user)
    if request.method == "POST":
        form = XForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect("X_list")
    else:
        form = XForm(instance=tweet)
    return render(request, "X_form.html", {'form': form})


# Delete tweet
def delete_tweet(request, X_id):
    tweet = get_object_or_404(Tweet, pk=X_id, user=request.user)
    if request.method == "POST":
        tweet.delete()
        return redirect("X_list")
    return render(request, 'X_delete.html', {'tweet': tweet})

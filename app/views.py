from django.shortcuts import render, get_object_or_404, HttpResponseRedirect
from .forms import FirstForm
from .models import FirstModel

def create_view(request):
    form = FirstForm(request.POST or None)
    if form.is_valid():
        form.save()
        return HttpResponseRedirect('/')
    return render(request, "app/create_view.html", {"form": form})

def list_view(request):
    data = FirstModel.objects.all()
    return render(request, "app/list_view.html", {"dataset": data})

def detail_view(request, id):
    data = get_object_or_404(FirstModel, id=id)
    return render(request, "app/detail_view.html", {"data": data})

def update_view(request, id):
    obj = get_object_or_404(FirstModel, id=id)
    form = FirstForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return HttpResponseRedirect(f"/{id}/")

    return render(request, "app/update_view.html", {"form": form})

def delete_view(request, id):
    obj = get_object_or_404(FirstModel, id=id)
    if request.method == "POST":
        obj.delete()
        return HttpResponseRedirect("/")

    return render(request, "app/delete_view.html", {})

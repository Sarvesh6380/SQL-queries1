from django. shortcuts import render, redirect
from .models import students
from .forms import StudentForm

#for class based view
from django.views.generic import ListView
from django. views.generic import DetailView

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(
    request,
    'student_form.html',
    {'form': form},
)

class StudentListView(ListView):
    model = students
    template_name = 'student_list.html'
    context_object_name = 'students'
    
class StudentDetailView(DetailView):
    model = students
    template_name = 'student_detail.html'


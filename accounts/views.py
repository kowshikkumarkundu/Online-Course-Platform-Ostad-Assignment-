from django.shortcuts import render
from accounts import forms
from django.shortcuts import redirect
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm


def home(request):
    return render(request,'home.html')

def student_sign_up(request):
    form = forms.RegisterStudentForm()
    if request.method=='POST':
        form = forms.RegisterStudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_signin')
    return render(request,'accounts/signup.html',{'form':form})


def student_sign_in(request):
    form = forms.StudentLoginForm()
    if request.method == 'POST':
        form = forms.StudentLoginForm(request,data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(request,username=username,password=password)

            if user is not None:
                login(request,user)
                return redirect('my_enrollment')
    return render(request,'accounts/signin.html',{'form':form})

def student_sign_out(request):
    logout(request)
    return redirect('user_signin')

@login_required
def my_enrollment(request):
    return render(request,'accounts/my_enrollment.html')

@login_required
def change_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("my_enrollment")

    else:
        form = PasswordChangeForm(user=request.user)

    return render(
        request,
        "accounts/change_password.html",
        {"form": form},
    )
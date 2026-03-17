from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Todo

# ================= HOME =================
@login_required
def home(request):
    todos = Todo.objects.filter(user=request.user).order_by('-created_at')

    # Calculate stats
    total_count = todos.count()
    completed_count = todos.filter(completed=True).count()
    pending_count = todos.filter(completed=False).count()

    context = {
        'todos': todos,
        'total_count': total_count,
        'completed_count': completed_count,
        'pending_count': pending_count,
    }
    return render(request, 'index.html', context)

# ================= REGISTER =================
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        email = request.POST.get('email').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registration successful!")
        return redirect('login')

    return render(request, 'register.html')

# ================= LOGIN =================
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')

# ================= LOGOUT =================
@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

# ================= ADD TODO =================
@login_required
def add_todo(request):
    if request.method == 'POST':
        text = request.POST.get('text').strip()
        priority = request.POST.get('priority')

        if text:
            Todo.objects.create(
                user=request.user,
                text=text,
                priority=priority
            )
    return redirect('home')

# ================= TOGGLE =================
@login_required
def toggle_todo(request, id):
    if request.method == 'POST':
        try:
            todo = Todo.objects.get(id=id, user=request.user)
            todo.completed = not todo.completed
            todo.save()
        except Todo.DoesNotExist:
            messages.error(request, "Todo not found")
    return redirect('home')

# ================= DELETE =================
@login_required
def delete_todo(request, id):
    if request.method == 'POST':
        try:
            todo = Todo.objects.get(id=id, user=request.user)
            todo.delete()
        except Todo.DoesNotExist:
            messages.error(request, "Todo not found")
    return redirect('home')

# ================= CLEAR COMPLETED =================
@login_required
def clear_completed(request):
    if request.method == 'POST':
        Todo.objects.filter(user=request.user, completed=True).delete()
    return redirect('home')
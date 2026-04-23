from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from books.models import Book
from .forms import BookForm, RegisterForm, LoginForm


def forbidden(request, exception=None):
    message = str(exception) if exception else 'You do not have permission to access this page.'
    return render(request, '403.html', {'message': message}, status=403)


# Create your views here.
def home(request):
    books = Book.objects.all_books()
    return render(request, 'home.html', {'books': books})

def book_detail(request, id):
    """Display a single book detail"""
    book = Book.objects.by_id(id)
    if not book:
        return render(request, 'book_detail.html', {'book': None, 'error': 'Book not found.'}, status=404)
    return render(request, 'book_detail.html', {'book': book})

@login_required(login_url='login')
def add_book(request):
    """Add a new book"""
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            return redirect('book_detail', id=book.id)
    else:
        form = BookForm()

    return render(request, 'add_book.html', {'form': form})

@login_required(login_url='login')
def edit_book(request, id):
    """Edit an existing book"""
    book = Book.objects.by_id(id)
    if not book:
        return redirect('home')
    
    # Check if user owns this book
    if book.user != request.user:
        raise PermissionDenied('You can only edit books that you created.')
    
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', id=book.id)
    else:
        form = BookForm(instance=book)

    return render(request, 'edit_book.html', {'book': book, 'form': form})

@login_required(login_url='login')
def delete_book(request, id):
    """Delete a book"""
    book = Book.objects.by_id(id)
    if not book:
        return redirect('home')
    
    # Check if user owns this book
    if book.user != request.user:
        raise PermissionDenied('You can only delete books that you created.')
    
    if request.method == 'POST':
        book.delete()
        return redirect('home')
    
    return render(request, 'delete_book.html', {'book': book})

def register_view(request):
    """User registration"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = LoginForm(request)

    return render(request, 'login.html', {'form': form})

def logout_view(request):
    """User logout"""
    logout(request)
    return redirect('home')

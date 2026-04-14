import json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .json_utils import save_user_to_json
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import RegisterForm, ProfileUpdateForm, CommentForm # Осы жердегі ProfileUpdateForm қосылды
from .models import CustomUser, Comment
from .models import Article
from django.shortcuts import render, get_object_or_404


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            save_user_to_json(user)   # JSON-ға сақтау
            login(request, user)
            messages.success(request, f'Қош келдіңіз, {user.username}!')
            return redirect('home')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Қош келдіңіз, {user.username}!')
            return redirect(request.GET.get('next', '/'))
        else:
            error = 'Пайдаланушы аты немесе құпия сөз қате.'
    return render(request, 'login.html', {'error': error})


def logout_view(request):
    logout(request)
    messages.success(request, 'Сіз жүйеден шықтыңыз.')
    return redirect('home')


@csrf_exempt
@require_POST
def chatbot(request):
    """Anthropic API арқылы чат-бот"""
    try:
        body    = json.loads(request.body)
        message = body.get('message', '').strip()
        if not message:
            return JsonResponse({'error': 'Хабарлама бос'}, status=400)

        import anthropic
        from django.conf import settings

        client = anthropic.Anthropic(
            api_key=getattr(settings, 'ANTHROPIC_API_KEY', '')
        )
        response = client.messages.create(
            model='claude-sonnet-4-20250514',
            max_tokens=512,
            system=(
                'Сен Maqala сайтының кино кеңесшісісің. '
                'Кино, режиссерлер, фильмдер туралы сұрақтарға жауап бер. '
                'Қысқа және достық тонда жауап бер. '
                'Пайдаланушы қай тілде жазса сол тілде жауап бер.'
            ),
            messages=[{'role': 'user', 'content': message}]
        )
        return JsonResponse({'reply': response.content[0].text})

    except ImportError:
        return JsonResponse({
            'reply': '⚠️ pip install anthropic командасын орында'
        })
    except Exception as e:
        return JsonResponse({'reply': f'Қате: {str(e)}'})

def chatbot_page(request):
    """Чат-бот беті"""
    return render(request, 'chatbot_flask.html')


def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ақпаратыңыз жаңартылды!')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, 'profile.html', {'form': form})

def home(request):
    articles = Article.objects.all().order_by('-created_at') # Барлық мақаланы алу
    return render(request, 'maqala.html', {'articles': articles})

# МЫНА ЖАҢА ФУНКЦИЯНЫ ҚОС:
def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'article_detail.html', {'article': article})
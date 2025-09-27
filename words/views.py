import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.utils import timezone
from .models import Word, Category
from difflib import SequenceMatcher

def word_list(request):
    levels = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
    level_items = [(lvl, Word.objects.filter(level=lvl).count()) for lvl in levels]
    return render(request, 'words/word_list.html', {
        'level_items': level_items,
    })

def vocab_category_overview(request):
    """Show vocabulary category overview with all levels and search functionality"""
    levels = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
    level_items = [(lvl, Word.objects.filter(level=lvl).count()) for lvl in levels]
    
    # Search functionality
    search_query = request.GET.get('q', '').strip()
    search_results = []
    
    if search_query:
        # Search across all words in all levels
        search_words = Word.objects.filter(
            Q(word__icontains=search_query) | 
            Q(translation__icontains=search_query) |
            Q(article__icontains=search_query)
        ).select_related('category').order_by('level', 'word')
        
        # Group results by level
        search_results_by_level = {}
        for word in search_words:
            level = word.level
            if level not in search_results_by_level:
                search_results_by_level[level] = []
            search_results_by_level[level].append(word)
        
        search_results = search_results_by_level
    
    return render(request, 'words/vocab_category_overview.html', {
        'level_items': level_items,
        'search_query': search_query,
        'search_results': search_results,
        'has_search_results': bool(search_results),
    })


def vocab_level(request, level):
    level = level.upper()
    
    # Get categories for this level
    categories = Category.objects.filter(word__level=level).distinct().order_by('name')
    
    # Get category counts
    category_items = []
    for category in categories:
        count = Word.objects.filter(level=level, category=category).count()
        if count > 0:
            category_items.append((category, count))
    
    return render(request, 'words/vocab_level.html', {
        'level': level,
        'category_items': category_items,
        'has_categories': len(category_items) > 0,
    })

def vocab_category(request, level, category_slug):
    level = level.upper()
    
    try:
        category = Category.objects.get(slug=category_slug)
    except Category.DoesNotExist:
        messages.error(request, f"Category not found.")
        return redirect('vocab_level', level=level)
    
    q = request.GET.get('q', '').strip()
    qs = Word.objects.filter(level=level, category=category)
    if q:
        qs = qs.filter(Q(word__icontains=q) | Q(translation__icontains=q))
    count = qs.count()
    if count == 0:
        messages.warning(request, f"{level} {category.name} has no data yet.")
        return redirect('vocab_level', level=level)
    
    words_qs = qs.order_by('word')
    paginator = Paginator(words_qs, 20)
    page_param = request.GET.get('page', None)
    try:
        page = int(page_param) if page_param is not None else 1
        if page < 1:
            page = 1
    except (TypeError, ValueError):
        page = 1
    try:
        words_page = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        words_page = paginator.page(1)
    
    return render(request, 'words/vocab_category.html', {
        'level': level,
        'category': category,
        'words': words_page,
        'page_obj': words_page,
        'paginator': paginator,
        'q': q,
        'has_words': count > 0,
    })

def quiz_setup(request):
    level = request.GET.get('level')
    category_slug = request.GET.get('category')
    
    if level:
        qs = Word.objects.filter(level=level.upper())
        if category_slug:
            try:
                category = Category.objects.get(slug=category_slug)
                qs = qs.filter(category=category)
            except Category.DoesNotExist:
                pass
        words_count = qs.count()
    else:
        words_count = Word.objects.count()
    
    return render(request, 'words/quiz_setup.html', {
        'words_count': words_count, 
        'level': level,
        'category': category_slug
    })


import random
from django.shortcuts import render, redirect
from .models import Word, Category
from difflib import SequenceMatcher

def quiz_start(request):
    num_words = int(request.GET.get('num_words', 5))
    tolerant_mode = request.GET.get('tolerant_mode') == 'on'
    level = request.GET.get('level')
    category_slug = request.GET.get('category')

    if level:
        qs = Word.objects.filter(level=level.upper())
        if category_slug:
            try:
                category = Category.objects.get(slug=category_slug)
                qs = qs.filter(category=category)
            except Category.DoesNotExist:
                pass
        all_words = list(qs)
    else:
        all_words = list(Word.objects.all())
    
    words = random.sample(all_words, min(num_words, len(all_words)))

    request.session['quiz_words'] = [w.id for w in words]
    request.session['tolerant_mode'] = tolerant_mode
    request.session['quiz_level'] = level.upper() if level else None
    request.session['quiz_category'] = category_slug
    request.session['answers'] = {}  # empty dict to store answers
    request.session['quiz_start_time'] = str(timezone.localtime().strftime("%H:%M"))  # Track quiz start time

    return redirect('quiz_question', index=0)


def quiz_question(request, index):
    word_ids = request.session.get('quiz_words', [])
    answers = request.session.get('answers', {})

    if index < 0 or index >= len(word_ids):
        return redirect('quiz_result')

    word = Word.objects.get(id=word_ids[index])

    if request.method == 'POST':
        user_answer = request.POST.get('answer', '').strip()
        answers[str(word.id)] = user_answer
        request.session['answers'] = answers

        # next or submit
        if 'next' in request.POST:
            return redirect('quiz_question', index=index + 1)
        elif 'prev' in request.POST:
            return redirect('quiz_question', index=index - 1)
        elif 'submit' in request.POST:
            return redirect('quiz_result')

    total_questions = len(word_ids)
    progress_percent = int(((index) / total_questions) * 100) if total_questions else 0

    return render(request, 'words/quiz_question.html', {
        'word': word,
        'index': index,
        'total': total_questions,
        'answer': answers.get(str(word.id), ''),
        'progress_percent': progress_percent,
    })


def quiz_result(request):
    word_ids = request.session.get('quiz_words', [])
    answers = request.session.get('answers', {})
    tolerant_mode = request.session.get('tolerant_mode', False)
    
    # Store quiz context before clearing session
    quiz_level = request.session.get('quiz_level')
    quiz_category = request.session.get('quiz_category')

    results = []
    correct_count = 0
    mistakes = []  # Track mistakes for review

    for wid in word_ids:
        word = Word.objects.get(id=wid)
        user_answer = answers.get(str(wid), '')

        # Handle words without articles (like colors)
        if word.article:
            correct_answer = f"{word.article} {word.word}"
        else:
            correct_answer = word.word
            
        if tolerant_mode:
            similarity = SequenceMatcher(None, user_answer.lower(), correct_answer.lower()).ratio()
            correct = similarity > 0.8
        else:
            correct = user_answer.lower() == correct_answer.lower()

        if correct:
            correct_count += 1
        else:
            # Add mistake to session for review (check for duplicates)
            mistake_key = f"vocab_{word.id}_{user_answer.lower()}"
            existing_mistakes = request.session.get('mistakes', [])
            
            # Check if this exact mistake already exists
            is_duplicate = any(
                m.get('type') == 'vocabulary' and 
                m.get('english') == word.translation and 
                m.get('user_answer', '').lower() == user_answer.lower()
                for m in existing_mistakes
            )
            
            if not is_duplicate:
                mistake = {
                    'type': 'vocabulary',
                    'english': word.translation,
                    'correct_answer': correct_answer,
                    'user_answer': user_answer,
                    'level': word.level,
                    'category': word.category.name if word.category else 'General',
                    'timestamp': request.session.get('quiz_start_time', 'Unknown')
                }
                mistakes.append(mistake)

        results.append({
            'english': word.translation,
            'correct_answer': correct_answer,
            'user_answer': user_answer,
            'is_correct': correct,
        })

    # Store mistakes in session
    if mistakes:
        existing_mistakes = request.session.get('mistakes', [])
        existing_mistakes.extend(mistakes)
        request.session['mistakes'] = existing_mistakes

    total = len(word_ids)
    score_percentage = round((correct_count / total) * 100, 2) if total > 0 else 0

    # 🔒 clear session so user can't revisit quiz
    request.session.pop('quiz_words', None)
    request.session.pop('answers', None)
    request.session.pop('tolerant_mode', None)
    request.session.pop('quiz_start_time', None)
    request.session.pop('quiz_level', None)
    request.session.pop('quiz_category', None)

    return render(request, 'words/quiz_result.html', {
        'results': results,
        'correct_count': correct_count,
        'total': total,
        'score_percentage': score_percentage,
        'mistakes_count': len(mistakes),
        'quiz_level': quiz_level,
        'quiz_category': quiz_category,
    })


def mistakes_review(request):
    """Show all mistakes from current session"""
    mistakes = request.session.get('mistakes', [])
    
    # Group mistakes by type
    vocab_mistakes = [m for m in mistakes if m['type'] == 'vocabulary']
    grammar_mistakes = [m for m in mistakes if m['type'] == 'grammar']
    
    return render(request, 'words/mistakes_review.html', {
        'mistakes': mistakes,
        'vocab_mistakes': vocab_mistakes,
        'grammar_mistakes': grammar_mistakes,
        'total_mistakes': len(mistakes),
        'vocab_count': len(vocab_mistakes),
        'grammar_count': len(grammar_mistakes),
    })


def clear_mistakes(request):
    """Clear all mistakes from session"""
    request.session.pop('mistakes', None)
    messages.success(request, "All mistakes cleared!")
    return redirect('mistakes_review')

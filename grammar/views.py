import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.utils import timezone
from .models import GrammarCategory, GrammarSubcategory, GrammarQuestion
from difflib import SequenceMatcher

def grammar_list(request):
    """Show all grammar categories with search functionality"""
    try:
        print("Starting grammar_list view...")
        
        # Test basic database access
        print("Testing database access...")
        categories_count = GrammarCategory.objects.count()
        print(f"Found {categories_count} categories")
        
        # Test basic query
        categories = GrammarCategory.objects.all().order_by('name')
        print(f"Retrieved {len(categories)} categories")
        
        category_items = []
        
        for i, category in enumerate(categories):
            try:
                print(f"Processing category {i+1}: {category.name}")
                subcategories = GrammarSubcategory.objects.filter(grammar_category=category)
                print(f"  Found {len(subcategories)} subcategories")
                
                question_count = GrammarQuestion.objects.filter(grammar_category=category).count()
                print(f"  Found {question_count} questions")
                
                if question_count > 0:
                    category_items.append({
                        'category': category,
                        'subcategories': subcategories,
                        'question_count': question_count
                    })
                    print(f"  Added to category_items")
            except Exception as e:
                # Log the error but continue processing other categories
                import traceback
                print(f"Error processing category {category.name}: {e}")
                print(f"Category error traceback: {traceback.format_exc()}")
                continue
        
        print(f"Processed {len(category_items)} valid categories")
        
        # Search functionality
        search_query = request.GET.get('q', '').strip()
        search_results = []
        
        if search_query:
            print(f"Processing search query: {search_query}")
            try:
                # Search across all grammar questions
                search_questions = GrammarQuestion.objects.filter(
                    Q(english_sentence__icontains=search_query) | 
                    Q(german_answer__icontains=search_query) |
                    Q(explanation__icontains=search_query) |
                    Q(grammar_category__name__icontains=search_query) |
                    Q(grammar_subcategory__name__icontains=search_query)
                ).select_related('grammar_category', 'grammar_subcategory').order_by('grammar_category__name', 'grammar_subcategory__name')
                
                print(f"Found {len(search_questions)} search results")
                
                # Group results by category
                search_results_by_category = {}
                for question in search_questions:
                    try:
                        category = question.grammar_category
                        if category not in search_results_by_category:
                            search_results_by_category[category] = []
                        search_results_by_category[category].append(question)
                    except Exception as e:
                        # Skip problematic questions
                        import traceback
                        print(f"Error processing search question {question.id}: {e}")
                        print(f"Question error traceback: {traceback.format_exc()}")
                        continue
                
                search_results = search_results_by_category
                print(f"Grouped into {len(search_results)} categories")
            except Exception as e:
                import traceback
                print(f"Error in search functionality: {e}")
                print(f"Search error traceback: {traceback.format_exc()}")
                search_results = []
        
        print("Rendering template...")
        return render(request, 'grammar/grammar_list.html', {
            'category_items': category_items,
            'has_categories': len(category_items) > 0,
            'search_query': search_query,
            'search_results': search_results,
            'has_search_results': bool(search_results),
        })
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Critical error in grammar_list view: {e}")
        print(f"Full traceback: {error_details}")
        # Return a basic error page or redirect
        from django.http import HttpResponseServerError
        return HttpResponseServerError(f"An error occurred while loading the grammar page. Error: {str(e)}")

def grammar_list_minimal(request):
    """Minimal version for testing"""
    from django.http import HttpResponse
    return HttpResponse("Grammar page is working! This is a minimal test.")

def grammar_category(request, category_slug):
    """Show subcategories within a grammar category"""
    try:
        category = GrammarCategory.objects.get(slug=category_slug)
    except GrammarCategory.DoesNotExist:
        messages.error(request, "Grammar category not found.")
        return redirect('grammar_list')
    
    subcategories = GrammarSubcategory.objects.filter(grammar_category=category).order_by('name')
    subcategory_items = []
    
    for subcategory in subcategories:
        question_count = GrammarQuestion.objects.filter(grammar_subcategory=subcategory).count()
        if question_count > 0:
            subcategory_items.append((subcategory, question_count))
    
    return render(request, 'grammar/grammar_category.html', {
        'category': category,
        'subcategory_items': subcategory_items,
        'has_subcategories': len(subcategory_items) > 0,
    })

def grammar_subcategory(request, category_slug, subcategory_slug):
    """Show questions within a grammar subcategory"""
    try:
        category = GrammarCategory.objects.get(slug=category_slug)
        subcategory = GrammarSubcategory.objects.get(slug=subcategory_slug, grammar_category=category)
    except (GrammarCategory.DoesNotExist, GrammarSubcategory.DoesNotExist):
        messages.error(request, "Grammar subcategory not found.")
        return redirect('grammar_list')
    
    q = request.GET.get('q', '').strip()
    qs = GrammarQuestion.objects.filter(grammar_subcategory=subcategory)
    if q:
        qs = qs.filter(Q(english_sentence__icontains=q) | Q(german_answer__icontains=q))
    
    count = qs.count()
    if count == 0:
        messages.warning(request, f"{category.name} - {subcategory.name} has no questions yet.")
        return redirect('grammar_category', category_slug=category_slug)
    
    questions_qs = qs.order_by('created_at')
    paginator = Paginator(questions_qs, 10)  # 10 questions per page
    page_param = request.GET.get('page', None)
    try:
        page = int(page_param) if page_param is not None else 1
        if page < 1:
            page = 1
    except (TypeError, ValueError):
        page = 1
    try:
        questions_page = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        questions_page = paginator.page(1)
    
    return render(request, 'grammar/grammar_subcategory.html', {
        'category': category,
        'subcategory': subcategory,
        'questions': questions_page,
        'page_obj': questions_page,
        'paginator': paginator,
        'q': q,
        'has_questions': count > 0,
    })

def grammar_quiz_setup(request):
    """Setup quiz for grammar questions"""
    category_slug = request.GET.get('category')
    subcategory_slug = request.GET.get('subcategory')
    
    category = None
    subcategory = None
    
    if category_slug and subcategory_slug:
        try:
            category = GrammarCategory.objects.get(slug=category_slug)
            subcategory = GrammarSubcategory.objects.get(slug=subcategory_slug, grammar_category=category)
            questions_count = GrammarQuestion.objects.filter(grammar_subcategory=subcategory).count()
        except (GrammarCategory.DoesNotExist, GrammarSubcategory.DoesNotExist):
            questions_count = 0
            messages.error(request, "Grammar category or subcategory not found.")
    else:
        questions_count = GrammarQuestion.objects.count()
    
    return render(request, 'grammar/grammar_quiz_setup.html', {
        'questions_count': questions_count,
        'category': category_slug,
        'subcategory': subcategory_slug,
        'category_obj': category,
        'subcategory_obj': subcategory,
    })

def grammar_quiz_start(request):
    """Start grammar quiz"""
    num_questions = int(request.GET.get('num_questions', 5))
    category_slug = request.GET.get('category')
    subcategory_slug = request.GET.get('subcategory')
    
    if category_slug and subcategory_slug:
        try:
            category = GrammarCategory.objects.get(slug=category_slug)
            subcategory = GrammarSubcategory.objects.get(slug=subcategory_slug, grammar_category=category)
            all_questions = list(GrammarQuestion.objects.filter(grammar_subcategory=subcategory))
        except (GrammarCategory.DoesNotExist, GrammarSubcategory.DoesNotExist):
            all_questions = []
    else:
        all_questions = list(GrammarQuestion.objects.all())
    
    if not all_questions:
        messages.error(request, "No questions available for this selection.")
        return redirect('grammar_quiz_setup', category=category_slug, subcategory=subcategory_slug)
    
    questions = random.sample(all_questions, min(num_questions, len(all_questions)))
    
    request.session['grammar_questions'] = [q.id for q in questions]
    request.session['answers'] = {}
    request.session['grammar_quiz_category'] = category_slug
    request.session['grammar_quiz_subcategory'] = subcategory_slug
    request.session['grammar_quiz_start_time'] = str(timezone.localtime().strftime("%H:%M"))  # Track quiz start time
    
    return redirect('grammar_quiz_question', index=0)

def grammar_quiz_question(request, index):
    """Show individual grammar quiz question"""
    question_ids = request.session.get('grammar_questions', [])
    answers = request.session.get('answers', {})
    
    if index < 0 or index >= len(question_ids):
        return redirect('grammar_quiz_result')
    
    question = GrammarQuestion.objects.get(id=question_ids[index])
    
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '').strip()
        answers[str(question.id)] = user_answer
        request.session['answers'] = answers
        
        if 'next' in request.POST:
            return redirect('grammar_quiz_question', index=index + 1)
        elif 'prev' in request.POST:
            return redirect('grammar_quiz_question', index=index - 1)
        elif 'submit' in request.POST:
            return redirect('grammar_quiz_result')
    
    total_questions = len(question_ids)
    progress_percent = int(((index) / total_questions) * 100) if total_questions else 0
    
    return render(request, 'grammar/grammar_quiz_question.html', {
        'question': question,
        'index': index,
        'total': total_questions,
        'answer': answers.get(str(question.id), ''),
        'progress_percent': progress_percent,
    })

def grammar_quiz_result(request):
    """Show grammar quiz results"""
    question_ids = request.session.get('grammar_questions', [])
    answers = request.session.get('answers', {})
    
    # Store quiz context before clearing session
    quiz_category = request.session.get('grammar_quiz_category')
    quiz_subcategory = request.session.get('grammar_quiz_subcategory')
    
    results = []
    correct_count = 0
    mistakes = []  # Track mistakes for review
    
    for qid in question_ids:
        question = GrammarQuestion.objects.get(id=qid)
        user_answer = answers.get(str(qid), '')
        
        # Check if answer is correct (exact match or in alternatives)
        correct_answers = [question.german_answer.lower()] + [alt.lower() for alt in question.alternative_answers]
        user_answer_lower = user_answer.lower().strip()
        
        correct = user_answer_lower in correct_answers
        
        if correct:
            correct_count += 1
        else:
            # Add mistake to session for review (check for duplicates)
            existing_mistakes = request.session.get('mistakes', [])
            
            # Check if this exact mistake already exists
            is_duplicate = any(
                m.get('type') == 'grammar' and 
                m.get('english') == question.english_sentence and 
                m.get('user_answer', '').lower() == user_answer.lower()
                for m in existing_mistakes
            )
            
            if not is_duplicate:
                mistake = {
                    'type': 'grammar',
                    'english': question.english_sentence,
                    'correct_answer': question.german_answer,
                    'user_answer': user_answer,
                    'category': question.grammar_category.name,
                    'subcategory': question.grammar_subcategory.name,
                    'explanation': question.explanation,
                    'timestamp': request.session.get('grammar_quiz_start_time', 'Unknown')
                }
                mistakes.append(mistake)
        
        results.append({
            'question': question,
            'user_answer': user_answer,
            'correct_answer': question.german_answer,
            'is_correct': correct,
            'explanation': question.explanation,
        })
    
    # Store mistakes in session
    if mistakes:
        existing_mistakes = request.session.get('mistakes', [])
        existing_mistakes.extend(mistakes)
        request.session['mistakes'] = existing_mistakes
    
    total = len(question_ids)
    score_percentage = round((correct_count / total) * 100, 2) if total > 0 else 0
    
    # Clear session
    request.session.pop('grammar_questions', None)
    request.session.pop('answers', None)
    request.session.pop('grammar_quiz_start_time', None)
    request.session.pop('grammar_quiz_category', None)
    request.session.pop('grammar_quiz_subcategory', None)
    
    return render(request, 'grammar/grammar_quiz_result.html', {
        'results': results,
        'correct_count': correct_count,
        'total': total,
        'score_percentage': score_percentage,
        'mistakes_count': len(mistakes),
        'quiz_category': quiz_category,
        'quiz_subcategory': quiz_subcategory,
    })
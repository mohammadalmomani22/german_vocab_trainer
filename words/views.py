import random
from django.shortcuts import render, redirect
from .models import Word
from difflib import SequenceMatcher

def word_list(request):
    words = Word.objects.all()
    return render(request, 'words/word_list.html', {'words': words})

def quiz_setup(request):
    words_count = Word.objects.count()
    return render(request, 'words/quiz_setup.html', {'words_count': words_count})


import random
from django.shortcuts import render, redirect
from .models import Word
from difflib import SequenceMatcher

def quiz_start(request):
    num_words = int(request.GET.get('num_words', 5))
    tolerant_mode = request.GET.get('tolerant_mode') == 'on'

    all_words = list(Word.objects.all())
    words = random.sample(all_words, min(num_words, len(all_words)))

    request.session['quiz_words'] = [w.id for w in words]
    request.session['tolerant_mode'] = tolerant_mode
    request.session['answers'] = {}  # empty dict to store answers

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

    return render(request, 'words/quiz_question.html', {
        'word': word,
        'index': index,
        'total': len(word_ids),
        'answer': answers.get(str(word.id), ''),
    })


def quiz_result(request):
    word_ids = request.session.get('quiz_words', [])
    answers = request.session.get('answers', {})
    tolerant_mode = request.session.get('tolerant_mode', False)

    results = []
    correct_count = 0

    for wid in word_ids:
        word = Word.objects.get(id=wid)
        user_answer = answers.get(str(wid), '')

        if tolerant_mode:
            similarity = SequenceMatcher(None, user_answer.lower(), f"{word.article} {word.word}".lower()).ratio()
            correct = similarity > 0.8
        else:
            correct = user_answer.lower() == f"{word.article} {word.word}".lower()

        if correct:
            correct_count += 1

        results.append({
            'english': word.translation,
            'correct_answer': f"{word.article} {word.word}",
            'user_answer': user_answer,
            'is_correct': correct,
        })

    total = len(word_ids)
    score_percentage = round((correct_count / total) * 100, 2) if total > 0 else 0

    # 🔒 clear session so user can't revisit quiz
    request.session.pop('quiz_words', None)
    request.session.pop('answers', None)
    request.session.pop('tolerant_mode', None)

    return render(request, 'words/quiz_result.html', {
        'results': results,
        'correct_count': correct_count,
        'total': total,
        'score_percentage': score_percentage,
    })

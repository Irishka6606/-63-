def word_counts(text):
    if not text:
        return {}
    punct = '.,!?:;'
    counts = {}
    for w in text.lower().split():
        w = w.strip(punct)
        if w:
            counts[w] = counts.get(w, 0) + 1
    return counts

def print_sorted_counts(counts):
    print('\nСлова по алфавиту:')
    for w in sorted(counts):
        print(f'  {w}: {counts[w]}')

def common_topics(first, second):
    return sorted(list(set(first) & set(second)))

def all_topics(first, second):
    return sorted(list(set(first) | set(second)))

def create_record_dict(title, hours):
    rec = {'title': title, 'hours': hours}
    rec['hours'] += 5
    rec['completed'] = False
    name, count = (rec['title'], rec['hours'])
    print(f'\nПара: {name}, {count}')
    return rec

def totals_by_category(records):
    totals = {}
    for r in records:
        cat = r.get('category')
        if cat:
            totals[cat] = totals.get(cat, 0) + r.get('amount', 0)
    return totals

def titles_in_category(records, category):
    return [r.get("title") for r in records if r.get("category") == category]
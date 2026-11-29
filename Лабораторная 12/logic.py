def validate_records(records):
    if not isinstance(records, list):
        raise ValueError('Корень JSON должен быть списком')

    seen_ids = set()
    for idx, item in enumerate(records):
        if not isinstance(item, dict):
            raise ValueError(f'Запись {idx} должна быть словарем')

        required_keys = ['id', 'title', 'category', 'amount', 'completed']
        for key in required_keys:
            if key not in item:
                raise ValueError(f'В записи {idx} отсутствует ключ "{key}"')

        if type(item['id']) is not int or item['id'] <= 0:
            raise ValueError(f'Запись {idx}: id должно быть положительным целым числом')
        if item['id'] in seen_ids:
            raise ValueError(f'Запись {idx}: id {item["id"]} не уникален')
        seen_ids.add(item['id'])

        if not isinstance(item['title'], str) or not item['title'].strip():
            raise ValueError(f'Запись {idx}: title должно быть непустой строкой')
        if not isinstance(item['category'], str) or not item['category'].strip():
            raise ValueError(f'Запись {idx}: category должно быть непустой строкой')

        if type(item['amount']) is not int or item['amount'] < 0:
            raise ValueError(f'Запись {idx}: amount должно быть целым неотрицательным числом')
        if type(item['completed']) is not bool:
            raise ValueError(f'Запись {idx}: completed должно быть строго bool')

def add_record(records, title, category, amount):
    if not title.strip():
        raise ValueError('Название не может быть пустым')
    if not category.strip():
        raise ValueError('Категория не может быть пустой')
    if type(amount) is not int or amount < 0:
        raise ValueError('Количество должно быть целым неотрицательным числом')

    new_id = max([r['id'] for r in records], default=0) + 1
    new_record = {
        'id': new_id,
        'title': title.strip(),
        'category': category.strip(),
        'amount': amount,
        'completed': False
    }
    records.append(new_record)
    return new_record

def find_records(records, query):
    if not query.strip():
        return []
    query_lower = query.strip().lower()
    return [r for r in records if query_lower in r['title'].lower()]

def set_completed(records, record_id, completed):
    for r in records:
        if r['id'] == record_id:
            r['completed'] = completed
            return True
    return False

def delete_record(records, record_id):
    for i, r in enumerate(records):
        if r['id'] == record_id:
            del records[i]
            return True
    return False

def statistics(records):
    if not records:
        return {'total': 0, 'completed': 0, 'uncompleted': 0, 'total_amount': 0, 'categories': {}}

    total = len(records)
    completed = sum(1 for r in records if r['completed'])
    uncompleted = total - completed
    total_amount = sum(r['amount'] for r in records)

    cats = {}
    for r in records:
        cat = r['category']
        cats[cat] = cats.get(cat, 0) + r['amount']

    sorted_cats = {k: cats[k] for k in sorted(cats.keys())}

    return {
        'total': total,
        'completed': completed,
        'uncompleted': uncompleted,
        'total_amount': total_amount,
        'categories': sorted_cats
    }
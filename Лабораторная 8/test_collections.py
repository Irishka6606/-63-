from collections_lab import (
    word_counts, print_sorted_counts, common_topics, all_topics,
    create_record_dict, totals_by_category, titles_in_category
)

if __name__ == '__main__':
    res = word_counts('Python, python! SQL')
    print(f'Словарь: {res}')
    assert res == {'python': 2, 'sql': 1}
    assert word_counts('!!!') == {}
    print_sorted_counts(res)

    assert common_topics(['python', 'sql', 'python'], ['sql', 'git']) == ['sql']
    assert all_topics(['python', 'sql', 'python'], ["sql", "git"]) == ['git', 'python', 'sql']
    assert common_topics([], ['git']) == []
    assert all_topics([], ['git']) == ['git']
    print('\nМножества работают')

    assert create_record_dict('Python', 4)['completed'] is False

    records = [
        {'title': 'A', 'category': 'основное', 'amount': 3},
        {'title': 'B', 'category': 'дополнительное', 'amount': 2},
        {'title': 'C', 'category': 'основное', 'amount': 4},
        {'title': 'D', 'category': 'дополнительное', 'amount': 1},
    ]
    rec_copy = [r.copy() for r in records]

    totals = totals_by_category(records)
    print(f'\nСводка: {totals}')
    assert totals == {'основное': 7, 'дополнительное': 3}

    titles = titles_in_category(records, 'основное')
    print(f"Поиск 'основное': {titles}")
    assert titles == ['A', 'C']
    assert titles_in_category(records, 'нет') == []
    assert records == rec_copy

    sorted_totals = sorted(totals.items(), key=lambda x: (-x[1], x[0]))
    print(f'Сортированная сводка: {sorted_totals}')

    print('\n Все тесты пройдены успешно!')
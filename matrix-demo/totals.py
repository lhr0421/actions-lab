def summarize(items):
    return {
        'total': len(items),
        'done': sum(item['done'] for item in items),
    }

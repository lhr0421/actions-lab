def find_titles(titles, query):
    query = query.strip().lower()
    return [title for title in titles if query in title.lower()]

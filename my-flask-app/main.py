from flask import Flask, render_template, request, redirect, url_for, session
from collections import defaultdict

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Needed for session

# In-memory storage for likes and comments (per session)
if 'likes' not in globals():
    likes = defaultdict(int)
if 'comments' not in globals():
    comments = defaultdict(list)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/stories')
def stories():
    return render_template('stories.html')

@app.route('/psychology')
def psychology():
    return render_template('psychology.html')

@app.route('/horror')
def horror():
    return render_template('horror.html')

@app.route('/article/<article_id>', methods=['GET', 'POST'])
def article_page(article_id):
    article_templates = {
        'ted-bundy': 'article_ted_bundy.html',
        'zodiac-killer': 'article_zodiac_killer.html',
        'jack-the-ripper': 'article_jack_the_ripper.html',
        'elizabeth-bathory': 'article_elizabeth_bathory.html',
        'unabomber': 'article_unabomber.html',
    }
    if article_id not in article_templates:
        return 'Article not found', 404
    if 'likes' not in session:
        session['likes'] = {}
    if 'comments' not in session:
        session['comments'] = {}
    if request.method == 'POST':
        if 'like' in request.form:
            session['likes'][article_id] = session['likes'].get(article_id, 0) + 1
            session.modified = True
        elif 'comment' in request.form:
            comment = request.form.get('comment_text', '').strip()
            if comment:
                session['comments'].setdefault(article_id, []).append(comment)
                session.modified = True
        return redirect(url_for('article_page', article_id=article_id))
    like_count = session['likes'].get(article_id, 0)
    article_comments = session['comments'].get(article_id, [])
    return render_template(
        article_templates[article_id],
        like_count=like_count,
        comments=article_comments
    )

if __name__ == '__main__':
    app.run(debug=True)

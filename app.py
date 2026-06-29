from flask import Flask, render_template, request, jsonify
from knowledge_base import KnowledgeBase

app = Flask(__name__)
kb = KnowledgeBase()

@app.route('/')
def index():
    stats = kb.get_statistics()
    guides = kb.get_all_guides()
    popular = sorted(guides, key=lambda x: x.get('views', 0), reverse=True)[:5]
    return render_template('index.html', stats=stats, popular=popular, categories=kb.categories)

@app.route('/guides')
def guides():
    category = request.args.get('category')
    search = request.args.get('search')
    if search:
        guides = kb.search_guides(search)
    elif category:
        guides = kb.get_guides_by_category(category)
    else:
        guides = kb.get_all_guides()
    return render_template('guides.html', guides=guides, categories=kb.categories, selected_category=category, search_query=search)

@app.route('/guide/<guide_id>')
def guide_detail(guide_id):
    guide = kb.get_guide_by_id(guide_id)
    if guide:
        kb.increment_view(guide_id)
        return render_template('guide_detail.html', guide=guide)
    return "Guide not found", 404

@app.route('/training')
def training():
    guides = kb.get_all_guides()
    modules = {}
    for category in kb.categories:
        modules[category] = [g for g in guides if g['category'] == category]
    return render_template('training.html', modules=modules)

@app.route('/analytics')
def analytics():
    stats = kb.get_statistics()
    guides = kb.get_all_guides()
    chart_data = {'guides': [], 'views': [], 'tickets_reduced': []}
    sorted_guides = sorted(guides, key=lambda x: x.get('views', 0), reverse=True)[:10]
    for guide in sorted_guides:
        title = guide['title'][:20] + '...' if len(guide['title']) > 20 else guide['title']
        chart_data['guides'].append(title)
        chart_data['views'].append(guide.get('views', 0))
        chart_data['tickets_reduced'].append(guide.get('support_tickets_reduced', 0))
    return render_template('analytics.html', stats=stats, chart_data=chart_data, guides=guides, categories=kb.categories)

@app.route('/api/guides', methods=['GET'])
def api_get_guides():
    guides = kb.get_all_guides()
    return jsonify({'total': len(guides), 'guides': guides})

@app.route('/api/guides/<guide_id>', methods=['GET'])
def api_get_guide(guide_id):
    guide = kb.get_guide_by_id(guide_id)
    if guide:
        return jsonify(guide)
    return jsonify({'error': 'Guide not found'}), 404

@app.route('/api/stats', methods=['GET'])
def api_get_stats():
    stats = kb.get_statistics()
    return jsonify(stats)

@app.route('/api/search', methods=['GET'])
def api_search():
    query = request.args.get('q', '')
    results = kb.search_guides(query)
    return jsonify({'query': query, 'results': results, 'count': len(results)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
from flask import Flask, request, render_template, session, redirect, url_for
from urlDetection import URLDetector  
from dotenv import load_dotenv
from scenarioModule import categories, shuffle, category_info, category_images, category_bg
import os

load_dotenv()  

app = Flask(__name__)

app.secret_key = os.environ.get('secretKey')
detector = URLDetector()

@app.route('/', methods=['GET', 'POST'])
def check_url():
    if request.method == 'POST':
        input_url = request.form.get('url').strip()
        if input_url:
            try:
                normalized_url = detector.normalize_url(input_url)
                api_result = detector.apiCheck(normalized_url)
                trigger_result = detector.heuristicCheck(normalized_url, api_result)
                result = detector.finalVerdict(api_result, trigger_result)
            except Exception as e:
                result = {"verdict": "error", "triggers": [f"Analysis failed: {str(e)}"]}
                normalized_url = input_url  
        else:
            result = {"verdict": "error", "triggers": ["No URL provided."]}
            normalized_url = None

        return render_template('index.html', url=normalized_url, result=result)    
    return render_template('index.html')  

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/learn', methods=['GET'])
def learn():
    session.clear()  
    return render_template('learn.html')

@app.route('/category', methods=['GET'])
def category_selection():
    return render_template('categories.html', category_images=category_images)

@app.route('/category', methods=['POST'])
def select_category():
    category = request.form.get('category')
    if not category or category not in categories:
        return redirect(url_for('learn'))  
    
    return render_template('category_info.html', category=category, category_info=category_info, category_bg=category_bg)

@app.route('/start_quiz', methods=['POST'])
def start_quiz():
    category = request.form.get('category')  
    if not category or category not in categories:
        return redirect(url_for('learn'))
    
    questions = categories[category]
    questions = shuffle(questions)  
    
    session['category'] = category
    session['questions'] = questions 
    session['current_index'] = 0
    session['answers'] = {}  
    
    return redirect(url_for('questions'))

@app.route('/questions')
def questions():
    if 'questions' not in session:
        return redirect(url_for('learn'))
    
    questions = session['questions']
    current_index = session['current_index']
    if current_index >= len(questions):
        return redirect(url_for('results'))
    
    question = questions[current_index]
    return render_template('questions.html', 
                          question=question, 
                          current_index=current_index + 1,
                          total=len(questions),
                          category=session['category'])

@app.route('/submit-answer', methods=['POST'])
def submit_answer():
    if 'questions' not in session:
        return redirect(url_for('learn'))
    
    question_id = request.form.get('question_id')
    selected_option = request.form.get('selected_option')
    
    if not selected_option or not question_id:
        return redirect(url_for('questions'))
    
    questions = session['questions']
    current_index = session['current_index']
    
    if current_index >= len(questions):
        return redirect(url_for('results'))
    
    question = questions[current_index]  
    
    if str(question_id) != str(question['id']):
        return redirect(url_for('questions'))
    
    try:
        selected_option = int(selected_option)
        if selected_option < 0 or selected_option >= len(question['options']):
            return redirect(url_for('questions'))
    except ValueError:
        return redirect(url_for('questions'))
    
    session['answers'][question_id] = selected_option
    session['current_index'] += 1
    
    if session['current_index'] >= len(questions):
        return redirect(url_for('results'))
    
    return redirect(url_for('questions'))

@app.route('/results')
def results():
    if 'questions' not in session:
        return redirect(url_for('learn'))
    
    questions = session['questions']
    answers = session['answers']
    score = 0
    total = len(questions)
    explanation = []
    category = session.get('category')  

    for q in questions:
        selected = answers.get(q['id'], -1)
        is_correct = selected == q['correct']
         
        if 0 <= selected < len(q['options']):
            selected_ans = q['options'][selected]
        else:
            raise ValueError('Invalid answer')
        
        explanation.append({
            'message': q.get('message'),
            'question': q.get('question'),
            'selected': selected_ans,
            'correct': q['options'][q['correct']],
            'explanation': q.get('explanation'),
            'is_correct': is_correct
        })
        if is_correct:
            score += 1

    return render_template('result.html',
                            score=score,
                            total=total,
                            explanation=explanation,
                            category=category)

if __name__ == '__main__':
    app.run(debug=True)

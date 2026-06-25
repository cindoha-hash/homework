from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    """Home page route to show available options."""
    return jsonify({
        'message': 'Welcome to the Calculator API!',
        'available_endpoints': {
            'add': '/add?a=10&b=5',
            'subtract': '/subtract?a=10&b=5',
            'multiply': '/multiply?a=10&b=5',
            'divide': '/divide?a=10&b=5'
        }
    })

@app.route('/add', methods=['GET'])
def add():
    a = float(request.args.get('a', 0))
    b = float(request.args.get('b', 0))
    return jsonify({
        'a': a,
        'b': b,
        'operation': 'addition',
        'result': a + b
    })

@app.route('/subtract', methods=['GET'])
def subtract():
    a = float(request.args.get('a', 0))
    b = float(request.args.get('b', 0))
    return jsonify({
        'a': a,
        'b': b,
        'operation': 'subtraction',
        'result': a - b
    })

@app.route('/multiply', methods=['GET'])
def multiply():
    a = float(request.args.get('a', 0))
    b = float(request.args.get('b', 0))
    return jsonify({
        'a': a,
        'b': b,
        'operation': 'multiplication',
        'result': a * b
    })

@app.route('/divide', methods=['GET'])
def divide():
    a = float(request.args.get('a', 0))
    b = float(request.args.get('b', 0))
    
    # Check for division by zero error
    if b == 0:
        return jsonify({
            'error': 'ZeroDivisionError',
            'message': 'Cannot divide by zero.'
        }), 400
        
    return jsonify({
        'a': a,
        'b': b,
        'operation': 'division',
        'result': a / b
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)

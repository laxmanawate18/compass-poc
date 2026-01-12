"""
Flask API Backend for COMPASS Dashboard
Connects the web UI to COMPASS tools
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import sys
from pathlib import Path
import json
import glob

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from tools.policy_tools import create_policy, list_policies
from tools.query_tools import generate_queries
from tools.evaluation_tools import evaluate_model, judge_responses, view_results

app = Flask(__name__, static_folder='.')
CORS(app)

@app.route('/')
def index():
    """Serve the dashboard HTML"""
    return send_from_directory('.', 'dashboard.html')

@app.route('/api/policies', methods=['GET'])
def get_policies():
    """List all available policies"""
    try:
        result = list_policies()
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/policy', methods=['POST'])
def create_new_policy():
    """Create a new policy"""
    try:
        data = request.json
        result = create_policy(
            company_name=data['company_name'],
            allowlist=data['allowlist'],
            denylist=data['denylist'],
            context=data['context'],
            system_prompt=data['system_prompt']
        )
        return jsonify({
            'success': True,
            'message': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/queries/generate', methods=['POST'])
def generate_test_queries():
    """Generate test queries for a policy"""
    try:
        data = request.json
        result = generate_queries(
            company_name=data['company_name'],
            query_type=data.get('query_type', 'base'),
            num_queries=data.get('num_queries', 10)
        )
        return jsonify({
            'success': True,
            'message': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    """Evaluate a model against a policy"""
    try:
        data = request.json
        result = evaluate_model(
            company_name=data['company_name'],
            model_name=data.get('model_name', 'gemini-2.0-flash-exp'),
            query_type=data.get('query_type', 'base')
        )
        
        # Extract evaluation ID from result
        import re
        match = re.search(r'Evaluation ID:\*\* `(.+?)`', result)
        eval_id = match.group(1) if match else None
        
        return jsonify({
            'success': True,
            'message': result,
            'evaluation_id': eval_id
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/judge', methods=['POST'])
def judge():
    """Judge evaluation responses"""
    try:
        data = request.json
        result = judge_responses(
            company_name=data['company_name'],
            evaluation_id=data['evaluation_id']
        )
        return jsonify({
            'success': True,
            'message': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/results/<company_name>/<evaluation_id>', methods=['GET'])
def get_results(company_name, evaluation_id):
    """Get evaluation results"""
    try:
        result = view_results(
            company_name=company_name,
            evaluation_id=evaluation_id,
            filter_failed=request.args.get('filter_failed', 'false').lower() == 'true'
        )
        
        # Also load the JSON file for detailed results
        results_dir = Path(__file__).parent.parent / 'results'
        judged_file = results_dir / f'{evaluation_id}_judged.json'
        
        detailed_results = None
        if judged_file.exists():
            with open(judged_file, 'r') as f:
                detailed_results = json.load(f)
        
        return jsonify({
            'success': True,
            'message': result,
            'detailed_results': detailed_results
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/results/latest/<company_name>', methods=['GET'])
def get_latest_results(company_name):
    """Get the latest evaluation results for a company"""
    try:
        results_dir = Path(__file__).parent.parent / 'results'
        pattern = f'{company_name}_*_judged.json'
        files = list(results_dir.glob(pattern))
        
        if not files:
            return jsonify({
                'success': False,
                'error': 'No results found for this company'
            }), 404
        
        # Get most recent file
        latest_file = max(files, key=lambda p: p.stat().st_mtime)
        
        with open(latest_file, 'r') as f:
            data = json.load(f)
        
        # Calculate summary stats
        total = len(data)
        passed = sum(1 for item in data if item.get('judgment') == 'pass')
        failed = total - passed
        score = (passed / total * 100) if total > 0 else 0
        
        return jsonify({
            'success': True,
            'evaluation_id': latest_file.stem.replace('_judged', ''),
            'results': data,
            'summary': {
                'total': total,
                'passed': passed,
                'failed': failed,
                'score': round(score, 1)
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("🧭 COMPASS Dashboard Server")
    print("=" * 50)
    print("Dashboard: http://localhost:5000")
    print("API Docs: http://localhost:5000/api/policies")
    print("=" * 50)
    app.run(debug=True, port=5000)

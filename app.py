"""
app.py - Flask Web Application for Natural Language to MicroPython Converter
Provides REST API and web interface
"""

from flask import Flask, request, jsonify, render_template_string
from nl_parser import MicroPythonParser
from code_generator import MicroPythonCodeGenerator
import json

app = Flask(__name__)
parser = MicroPythonParser()
generator = MicroPythonCodeGenerator()

# HTML Template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Natural Language to MicroPython Converter</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }
        
        .panel {
            background: white;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        .panel h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.8em;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .input-section textarea {
            width: 100%;
            height: 200px;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 16px;
            font-family: inherit;
            resize: vertical;
            transition: border-color 0.3s;
        }
        
        .input-section textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .generate-btn {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 20px;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        .generate-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        
        .generate-btn:active {
            transform: translateY(0);
        }
        
        .output-section pre {
            background: #1e1e1e;
            color: #d4d4d4;
            padding: 20px;
            border-radius: 10px;
            overflow-x: auto;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            line-height: 1.6;
            min-height: 300px;
            max-height: 600px;
            overflow-y: auto;
        }
        
        .copy-btn {
            padding: 10px 20px;
            background: #4caf50;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            margin-top: 15px;
            font-size: 16px;
            transition: background 0.3s;
        }
        
        .copy-btn:hover {
            background: #45a049;
        }
        
        .examples {
            background: white;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        .examples h3 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        .example-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 15px;
        }
        
        .example-item {
            padding: 15px;
            background: #f5f5f5;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
            border: 2px solid transparent;
        }
        
        .example-item:hover {
            background: #e8e8e8;
            border-color: #667eea;
            transform: translateY(-2px);
        }
        
        .analysis-section {
            margin-top: 20px;
            padding: 15px;
            background: #f0f4ff;
            border-radius: 10px;
            border-left: 4px solid #667eea;
        }
        
        .analysis-section h4 {
            color: #667eea;
            margin-bottom: 10px;
        }
        
        .analysis-item {
            margin: 8px 0;
            color: #555;
        }
        
        .analysis-item strong {
            color: #333;
        }
        
        .loading {
            display: none;
            text-align: center;
            margin-top: 20px;
        }
        
        .loading.active {
            display: block;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        @media (max-width: 1024px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>⚡ Natural Language to MicroPython Converter</h1>
            <p>Transform your ideas into ESP32 code instantly!</p>
        </div>
        
        <div class="main-content">
            <div class="panel input-section">
                <h2>📝 Your Command</h2>
                <textarea id="inputCommand" placeholder="e.g., Blink the LED three times when button is pressed...">Blink the LED three times</textarea>
                <button class="generate-btn" onclick="generateCode()">Generate MicroPython Code</button>
                <div class="loading" id="loading">
                    <div class="spinner"></div>
                    <p>Generating code...</p>
                </div>
            </div>
            
            <div class="panel output-section">
                <h2>⚡ Generated Code</h2>
                <pre id="outputCode"># Your generated MicroPython code will appear here...</pre>
                <button class="copy-btn" onclick="copyCode()">📋 Copy Code</button>
                <div id="analysis" class="analysis-section" style="display:none;">
                    <h4>🔍 Analysis</h4>
                    <div id="analysisContent"></div>
                </div>
            </div>
        </div>
        
        <div class="examples">
            <h3>💡 Try These Examples</h3>
            <div class="example-grid">
                <div class="example-item" onclick="setExample(this.textContent)">
                    Blink the LED three times
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Make the buzzer beep twice
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Turn on the LED when I press the button
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Keep blinking the light until I stop it
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Flash the onboard LED quickly
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Define a function to turn the LED on
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Read temperature and humidity from DHT sensor
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Measure distance and display on OLED
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Turn on relay when motion detected
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Connect to WiFi and send data
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Rotate servo to 90 degrees
                </div>
                <div class="example-item" onclick="setExample(this.textContent)">
                    Fade LED brightness slowly
                </div>
            </div>
        </div>
    </div>
    
    <script>
        function setExample(text) {
            document.getElementById('inputCommand').value = text.trim();
        }
        
        async function generateCode() {
            const input = document.getElementById('inputCommand').value.trim();
            if (!input) {
                alert('Please enter a command!');
                return;
            }
            
            const loading = document.getElementById('loading');
            const outputCode = document.getElementById('outputCode');
            const analysis = document.getElementById('analysis');
            
            loading.classList.add('active');
            outputCode.textContent = '# Generating...';
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ command: input })
                });
                
                const data = await response.json();
                
                if (data.code) {
                    outputCode.textContent = data.code;
                    
                    // Show analysis
                    if (data.analysis) {
                        const analysisContent = document.getElementById('analysisContent');
                        let html = '';
                        
                        if (data.analysis.components && data.analysis.components.length > 0) {
                            html += `<div class="analysis-item"><strong>Components:</strong> ${data.analysis.components.join(', ')}</div>`;
                        }
                        
                        if (data.analysis.actions && data.analysis.actions.length > 0) {
                            html += `<div class="analysis-item"><strong>Actions:</strong> ${data.analysis.actions.join(', ')}</div>`;
                        }
                        
                        if (data.analysis.timing && Object.keys(data.analysis.timing).length > 0) {
                            html += `<div class="analysis-item"><strong>Timing:</strong> ${JSON.stringify(data.analysis.timing)}</div>`;
                        }
                        
                        if (data.analysis.pins_used && data.analysis.pins_used.length > 0) {
                            html += `<div class="analysis-item"><strong>Pins Used:</strong> ${data.analysis.pins_used.join(', ')}</div>`;
                        }
                        
                        analysisContent.innerHTML = html;
                        analysis.style.display = 'block';
                    }
                } else {
                    outputCode.textContent = '# Error generating code';
                }
            } catch (error) {
                outputCode.textContent = '# Error: ' + error.message;
            } finally {
                loading.classList.remove('active');
            }
        }
        
        function copyCode() {
            const code = document.getElementById('outputCode').textContent;
            navigator.clipboard.writeText(code).then(() => {
                const btn = event.target;
                const originalText = btn.textContent;
                btn.textContent = '✅ Copied!';
                btn.style.background = '#45a049';
                setTimeout(() => {
                    btn.textContent = originalText;
                    btn.style.background = '#4caf50';
                }, 2000);
            });
        }
        
        // Allow Enter key to generate
        document.getElementById('inputCommand').addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && e.ctrlKey) {
                generateCode();
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Serve the main web interface"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/generate', methods=['POST'])
def generate():
    """
    API endpoint to generate MicroPython code
    Expects JSON: {"command": "your natural language command"}
    Returns JSON: {"code": "generated code", "analysis": {...}}
    """
    try:
        data = request.get_json()
        command = data.get('command', '')
        
        if not command:
            return jsonify({'error': 'No command provided'}), 400
        
        # Parse the command
        parsed_data = parser.parse(command)
        
        # Generate code with explanation
        result = generator.generate_with_explanation(parsed_data)
        
        return jsonify({
            'code': result['code'],
            'analysis': {
                'components': result['detected']['components'],
                'actions': result['detected']['actions'],
                'timing': result['detected']['timing'],
                'patterns': result['detected']['patterns'],
                'pins_used': result['pins_used'],
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/parse', methods=['POST'])
def parse_command():
    """
    API endpoint to only parse command without generating code
    """
    try:
        data = request.get_json()
        command = data.get('command', '')
        
        if not command:
            return jsonify({'error': 'No command provided'}), 400
        
        parsed_data = parser.parse(command)
        return jsonify(parsed_data)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/operations', methods=['GET'])
def list_operations():
    """
    API endpoint to list all available operations
    """
    operations = parser.operations_lib.get_all_operations()
    return jsonify({
        'count': len(operations),
        'operations': list(operations.keys())
    })

if __name__ == '__main__':
    print("=" * 60)
    print("Natural Language to MicroPython Code Generator")
    print("=" * 60)
    print("\nServer starting...")
    print("Open your browser and go to: http://localhost:5000")
    print("\nAPI Endpoints:")
    print("  POST /generate - Generate code from natural language")
    print("  POST /api/parse - Parse command without generating code")
    print("  GET /api/operations - List all available operations")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
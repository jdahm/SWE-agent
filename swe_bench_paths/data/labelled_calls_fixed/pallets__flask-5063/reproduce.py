from flask import Flask, Blueprint
import sys
import os

# Add the src directory to the path so we can import flask modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

app = Flask(__name__)
app.config['SERVER_NAME'] = 'test.local'

# Create blueprints
admin_blueprint = Blueprint('admin_blueprint', __name__)
test_subdomain_blueprint = Blueprint('test_subdomain_blueprint', __name__)

# Add routes to blueprints
@admin_blueprint.route('/home')
def admin_home():
    return 'Admin Home'

@test_subdomain_blueprint.route('/home')
def test_home():
    return 'Test Home'

# Register blueprints with subdomains
app.register_blueprint(admin_blueprint, url_prefix='', subdomain='admin')
app.register_blueprint(test_subdomain_blueprint, url_prefix='', subdomain='test')

# Add a route to the main app
@app.route('/static/<path:filename>')
def static_file(filename):
    return f'Static file: {filename}'

if __name__ == '__main__':
    # Print the current routes using our own implementation
    # to see the current behavior
    print("Current routes output:")
    print("-" * 80)
    
    with app.app_context():
        rules = list(app.url_map.iter_rules())
        if not rules:
            print("No routes were registered.")
            sys.exit(0)
            
        ignored_methods = set(("HEAD", "OPTIONS"))
        
        # Sort by endpoint
        rules = sorted(rules, key=lambda rule: rule.endpoint)
        
        rule_methods = [
            ", ".join(sorted(rule.methods - ignored_methods))
            for rule in rules
        ]
        
        headers = ("Endpoint", "Methods", "Rule")
        widths = (
            max(len(rule.endpoint) for rule in rules),
            max(len(methods) for methods in rule_methods),
            max(len(rule.rule) for rule in rules),
        )
        widths = [max(len(h), w) for h, w in zip(headers, widths)]
        row = "{{0:<{0}}}  {{1:<{1}}}  {{2:<{2}}}".format(*widths)
        
        print(row.format(*headers).strip())
        print(row.format(*("-" * width for width in widths)))
        
        for rule, methods in zip(rules, rule_methods):
            print(row.format(rule.endpoint, methods, rule.rule).rstrip())
            
        # Print subdomain information for debugging
        print("\nSubdomain information:")
        print("-" * 80)
        for rule in rules:
            print(f"Endpoint: {rule.endpoint}, Subdomain: {rule.subdomain}, Rule: {rule.rule}")

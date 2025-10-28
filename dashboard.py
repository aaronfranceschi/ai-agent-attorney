#!/usr/bin/env python
"""Web-based dashboard for managing investigations."""
import os
import json
from pathlib import Path


def generate_dashboard_html(reports_dir: str = "reports") -> str:
    """Generate an HTML dashboard summarizing all reports in a directory."""
    
    # Scan for JSON case files
    cases = []
    reports_path = Path(reports_dir)
    
    if reports_path.exists():
        for json_file in reports_path.glob("*.json"):
            try:
                with open(json_file, "r", encoding="utf-8") as f:
                    case_data = json.load(f)
                    cases.append(case_data)
            except Exception:
                pass

    # Generate HTML
    html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Agent Attorney - Case Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { 
            max-width: 1200px; 
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
        }
        h1 { 
            color: #333;
            margin-bottom: 10px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }
        .stat-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }
        .stat-card .number { 
            font-size: 32px; 
            font-weight: bold; 
            margin: 10px 0;
        }
        .stat-card .label { 
            font-size: 14px; 
            opacity: 0.9;
        }
        .cases-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 30px;
        }
        .cases-table th {
            background-color: #f5f5f5;
            padding: 12px;
            text-align: left;
            border-bottom: 2px solid #667eea;
            font-weight: 600;
        }
        .cases-table td {
            padding: 12px;
            border-bottom: 1px solid #eee;
        }
        .cases-table tr:hover {
            background-color: #f9f9f9;
        }
        .case-id {
            color: #667eea;
            font-weight: 600;
        }
        .timestamp {
            color: #999;
            font-size: 12px;
        }
        .no-cases {
            text-align: center;
            padding: 40px;
            color: #999;
        }
        footer {
            text-align: center;
            margin-top: 30px;
            color: #999;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>AI Agent Attorney - Case Management Dashboard</h1>
        <p style="color: #666; margin-bottom: 20px;">Track and manage judgment enforcement investigations</p>
        
        <div class="stats">
            <div class="stat-card">
                <div class="label">Total Cases</div>
                <div class="number">""" + str(len(cases)) + """</div>
            </div>
            <div class="stat-card">
                <div class="label">Reports Generated</div>
                <div class="number">""" + str(len(cases)) + """</div>
            </div>
            <div class="stat-card">
                <div class="label">Status</div>
                <div class="label" style="font-size: 20px; margin-top: 15px;">Active</div>
            </div>
        </div>
        
        <h2 style="margin-top: 40px; margin-bottom: 20px; color: #333;">Recent Cases</h2>
"""
    
    if cases:
        html += """
        <table class="cases-table">
            <thead>
                <tr>
                    <th>Case ID</th>
                    <th>Defendant</th>
                    <th>Plaintiff</th>
                    <th>Created</th>
                </tr>
            </thead>
            <tbody>
"""
        for case in sorted(cases, key=lambda x: x.get("created", ""), reverse=True)[:20]:
            html += f"""
                <tr>
                    <td><span class="case-id">{case.get('case_id', 'N/A')}</span></td>
                    <td>{case.get('defendant_name', 'Unknown')}</td>
                    <td>{case.get('plaintiff_name', 'N/A')}</td>
                    <td><span class="timestamp">{case.get('created', 'N/A')[:10]}</span></td>
                </tr>
"""
        html += """
            </tbody>
        </table>
"""
    else:
        html += """
        <div class="no-cases">
            <p>No cases found. Run the agent to create case reports.</p>
        </div>
"""
    
    html += """
        <footer>
            <p>AI Agent Attorney &copy; 2026 | Automated Judgment Enforcement Investigation Platform</p>
        </footer>
    </div>
</body>
</html>
"""
    return html


def main():
    """Generate and save dashboard."""
    dashboard_html = generate_dashboard_html()
    
    os.makedirs("reports", exist_ok=True)
    dashboard_path = "reports/dashboard.html"
    
    with open(dashboard_path, "w", encoding="utf-8") as f:
        f.write(dashboard_html)
    
    print(f"Dashboard generated: {dashboard_path}")
    print(f"Open in browser: file://{os.path.abspath(dashboard_path)}")


if __name__ == "__main__":
    main()

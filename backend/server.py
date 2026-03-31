from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse

DASHBOARD = {
    "workspace": "Mission Control",
    "status": "active",
    "lastUpdated": "2026-03-30 22:59 MST",
    "projects": [
        {
            "id": "mission-control",
            "name": "Mission Control Dashboard",
            "status": "In Progress",
            "progress": 68,
            "owner": "Billy",
            "priority": 1,
            "summary": "Local control center for projects, agents, memory, docs, approvals, and activity."
        },
        {
            "id": "career-optimization",
            "name": "Career Optimization Agent",
            "status": "Scaffolded",
            "progress": 35,
            "owner": "Billy",
            "priority": 2,
            "summary": "Four-step career optimization workflow and analyst planning agent."
        },
        {
            "id": "portfolio-demo",
            "name": "Portfolio Demo Agents",
            "status": "Planned",
            "progress": 20,
            "owner": "Billy",
            "priority": 3,
            "summary": "CSV cleaning, descriptive analytics, pivot tables, and graphs demo workflow."
        }
    ],
    "agents": [
        {
            "name": "Billy",
            "role": "Project Manager",
            "status": "Working",
            "task": "Turning Mission Control into a real runnable demo",
            "progress": 72
        },
        {
            "name": "Career Optimization Agent 2026",
            "role": "Career Strategist",
            "status": "Queued",
            "task": "Needs full workflow and notes import",
            "progress": 35
        },
        {
            "name": "Portfolio Analyst",
            "role": "Data Demo Agent",
            "status": "Queued",
            "task": "Build CSV-to-insights demonstration flow",
            "progress": 20
        }
    ],
    "sections": [
        "Projects",
        "Agents",
        "Content Approvals",
        "Council",
        "Calendar",
        "Memory",
        "Docs",
        "People",
        "Office",
        "Team"
    ],
    "activity": [
        "Audit complete: previous demo claims did not match the actual runnable app.",
        "Replaced Flask dependency path with built-in Python HTTP server.",
        "Building a real browser demo that can launch locally now.",
        "Next target: richer layout matching the Mission Control vision."
    ]
}

INDEX_HTML = """
<!doctype html>
<html>
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>Mission Control</title>
  <style>
    :root {
      --bg: #0b1020;
      --panel: #121a30;
      --panel2: #17213d;
      --text: #e9eefc;
      --muted: #9fb0d8;
      --accent: #67e8f9;
      --good: #34d399;
      --warn: #fbbf24;
      --border: rgba(255,255,255,.08);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: Inter, Arial, sans-serif;
      color: var(--text);
      background: linear-gradient(180deg, #0a0f1d 0%, #0e1630 100%);
    }
    .wrap {
      display: grid;
      grid-template-columns: 250px 1fr 340px;
      min-height: 100vh;
      gap: 16px;
      padding: 16px;
    }
    .panel {
      background: rgba(18,26,48,.92);
      border: 1px solid var(--border);
      border-radius: 18px;
      box-shadow: 0 10px 35px rgba(0,0,0,.25);
    }
    .sidebar, .rightbar { padding: 18px; }
    .brand {
      font-size: 24px;
      font-weight: 800;
      margin-bottom: 4px;
    }
    .sub { color: var(--muted); font-size: 13px; margin-bottom: 18px; }
    .nav-item {
      padding: 12px 14px;
      margin-bottom: 10px;
      border-radius: 12px;
      background: #10182c;
      color: var(--text);
      border: 1px solid transparent;
    }
    .nav-item.active {
      border-color: rgba(103,232,249,.35);
      background: linear-gradient(90deg, rgba(103,232,249,.12), rgba(103,232,249,.02));
    }
    .main { padding: 18px; }
    .hero {
      display: grid;
      grid-template-columns: 1.3fr .7fr;
      gap: 16px;
      margin-bottom: 16px;
    }
    .hero-card, .summary-card, .section-card, .agent-card, .activity-card {
      background: var(--panel2);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 16px;
    }
    .hero h1 { margin: 0 0 8px 0; font-size: 30px; }
    .muted { color: var(--muted); }
    .stats {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-top: 16px;
    }
    .stat {
      background: #0f1730;
      border-radius: 14px;
      padding: 14px;
      border: 1px solid var(--border);
    }
    .label { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: .08em; }
    .value { font-size: 28px; font-weight: 800; margin-top: 6px; }
    .grid2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }
    .progress {
      width: 100%; height: 10px; border-radius: 999px; background: #0d1427; overflow: hidden; margin-top: 10px;
    }
    .bar { height: 100%; background: linear-gradient(90deg, var(--accent), #60a5fa); }
    .list { display: grid; gap: 12px; }
    .tag {
      display: inline-block;
      padding: 6px 10px;
      border-radius: 999px;
      font-size: 12px;
      background: rgba(52,211,153,.13);
      color: #7ef0c2;
      border: 1px solid rgba(52,211,153,.2);
    }
    .warn { background: rgba(251,191,36,.13); color: #fcd56d; border-color: rgba(251,191,36,.2); }
    .small { font-size: 13px; }
    .agent-row { margin-bottom: 12px; }
    @media (max-width: 1100px) {
      .wrap { grid-template-columns: 1fr; }
      .hero, .grid2 { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class=\"wrap\">
    <aside class=\"panel sidebar\">
      <div class=\"brand\">Mission Control</div>
      <div class=\"sub\">Billy's command deck for boss</div>
      <div id=\"nav\"></div>
    </aside>
    <main class=\"panel main\">
      <div class=\"hero\">
        <div class=\"hero-card\">
          <h1>Operations Overview</h1>
          <div class=\"muted\">A real local demo of the Mission Control concept, now actually runnable.</div>
          <div class=\"stats\">
            <div class=\"stat\"><div class=\"label\">Projects</div><div class=\"value\" id=\"projectCount\">0</div></div>
            <div class=\"stat\"><div class=\"label\">Agents</div><div class=\"value\" id=\"agentCount\">0</div></div>
            <div class=\"stat\"><div class=\"label\">Status</div><div class=\"value\" style=\"font-size:20px\" id=\"statusText\">Active</div></div>
          </div>
        </div>
        <div class=\"summary-card\">
          <div class=\"label\">Current Focus</div>
          <div style=\"font-size:22px; font-weight:800; margin-top:8px;\">Build the first honest demo</div>
          <p class=\"muted small\">This version shows the structure boss asked for: projects, agents, activity, memory/docs/team sections, and a control-room layout.</p>
          <div class=\"tag\">Local Demo</div>
        </div>
      </div>
      <div class=\"grid2\">
        <section class=\"section-card\">
          <div class=\"label\">Priority Projects</div>
          <div id=\"projects\" class=\"list\" style=\"margin-top:14px\"></div>
        </section>
        <section class=\"section-card\">
          <div class=\"label\">Agent Console</div>
          <div id=\"agents\" class=\"list\" style=\"margin-top:14px\"></div>
        </section>
      </div>
    </main>
    <aside class=\"panel rightbar\">
      <div class=\"label\">Activity Feed</div>
      <div id=\"activity\" class=\"list\" style=\"margin-top:14px\"></div>
    </aside>
  </div>
  <script>
    async function load() {
      const res = await fetch('/api/dashboard');
      const data = await res.json();
      document.getElementById('projectCount').textContent = data.projects.length;
      document.getElementById('agentCount').textContent = data.agents.length;
      document.getElementById('statusText').textContent = data.status;

      const nav = document.getElementById('nav');
      nav.innerHTML = data.sections.map((s, i) => `<div class=\"nav-item ${i === 0 ? 'active' : ''}\">${s}</div>`).join('');

      const projects = document.getElementById('projects');
      projects.innerHTML = data.projects.map(p => `
        <div class=\"agent-card\">
          <div style=\"display:flex; justify-content:space-between; gap:12px; align-items:center;\">
            <div>
              <div style=\"font-weight:800; font-size:18px;\">${p.priority}. ${p.name}</div>
              <div class=\"muted small\">${p.summary}</div>
            </div>
            <span class=\"tag ${p.status === 'Planned' ? 'warn' : ''}\">${p.status}</span>
          </div>
          <div class=\"small muted\" style=\"margin-top:8px;\">Owner: ${p.owner}</div>
          <div class=\"progress\"><div class=\"bar\" style=\"width:${p.progress}%\"></div></div>
          <div class=\"small muted\" style=\"margin-top:6px;\">${p.progress}% complete</div>
        </div>`).join('');

      const agents = document.getElementById('agents');
      agents.innerHTML = data.agents.map(a => `
        <div class=\"agent-card agent-row\">
          <div style=\"display:flex; justify-content:space-between; align-items:center; gap:12px;\">
            <div>
              <div style=\"font-weight:800;\">${a.name}</div>
              <div class=\"muted small\">${a.role}</div>
            </div>
            <span class=\"tag ${a.status === 'Queued' ? 'warn' : ''}\">${a.status}</span>
          </div>
          <div class=\"small\" style=\"margin-top:8px;\">${a.task}</div>
          <div class=\"progress\"><div class=\"bar\" style=\"width:${a.progress}%\"></div></div>
        </div>`).join('');

      const activity = document.getElementById('activity');
      activity.innerHTML = data.activity.map(item => `<div class=\"activity-card small\">${item}</div>`).join('');
    }
    load();
  </script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        if path == '/api/dashboard':
            body = json.dumps(DASHBOARD).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path in ['/', '/index.html']:
            body = INDEX_HTML.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 3000), Handler)
    print('Mission Control demo running at http://127.0.0.1:3000')
    server.serve_forever()

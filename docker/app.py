from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cloud Automation Platform</title>
        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #1e293b);
                color: white;
                text-align: center;
                padding-top: 100px;
            }

            .container {
                max-width: 800px;
                margin: auto;
            }

            h1 {
                font-size: 48px;
                color: #38bdf8;
            }

            h2 {
                color: #94a3b8;
            }

            .card {
                background: rgba(255,255,255,0.08);
                padding: 20px;
                margin: 20px;
                border-radius: 12px;
            }

            .badge {
                display: inline-block;
                padding: 10px 20px;
                background: #22c55e;
                border-radius: 20px;
                margin-top: 20px;
                font-weight: bold;
            }

            ul {
                list-style: none;
                padding: 0;
            }

            li {
                margin: 10px;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <h1>☁ Cloud Automation Platform</h1>

            <h2>CI/CD Edition</h2>

            <div class="badge">
                Deployment Successful
            </div>

            <div class="card">
                <h3>Technology Stack</h3>

                <ul>
                    <li>✅ AWS EC2</li>
                    <li>✅ Terraform</li>
                    <li>✅ Ansible</li>
                    <li>✅ Docker</li>
                    <li>✅ GitHub Actions</li>
                    <li>✅ Nginx Reverse Proxy</li>
                    <li>✅ Python Flask</li>
                </ul>
            </div>

            <div class="card">
                <h3>Architecture</h3>

                GitHub → GitHub Actions → AWS EC2 →
                Docker → Flask → Nginx
            </div>

            <div class="card">
                <h3>Built By</h3>

                Sharooshan Pathmanathan
            </div>

        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
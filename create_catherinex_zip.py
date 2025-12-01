import os
import zipfile

project_name = 'CatherineX'
files = {
    'server.js': """const express = require('express');
const path = require('path');
const app = express();
const PORT = process.env.PORT || 3000;
app.use(express.static(path.join(__dirname, 'public')));
app.get('/', (req, res) => res.sendFile(path.join(__dirname, 'public', 'index.html')));
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));""",

    'package.json': """{
  \"name\": \"catherinex\",
  \"version\": \"1.0.0\",
  \"main\": \"server.js\",
  \"scripts\": {\"start\": \"node server.js\"},
  \"dependencies\": {\"express\": \"^4.19.2\"}
}""",

    'Dockerfile': """FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD [\"npm\", \"start\"]""",

    'render.yaml': """services:
  - type: web
    name: catherinex
    env: docker
    plan: free
    dockerfilePath: ./Dockerfile
    branch: main
    autoDeploy: true""",

    '.gitignore': "node_modules\n.env",

    'README_RENDER_DEPLOY.md': "Follow the Render deployment steps in the previous instructions.",

    'public/index.html': "<html><head><title>CatherineX</title></head><body><h1>Welcome to CatherineX!</h1></body></html>",
    'public/loginpage.html': "<html><body><h1>Login Page</h1></body></html>",
    'public/events.html': "<html><body><h1>Events</h1></body></html>",
    'public/event-details.html': "<html><body><h1>Event Details</h1></body></html>",
    'public/styles.css': "body { font-family: Arial; }",
    'public/script.js': "console.log('CatherineX JS loaded');",
    'public/assets/README.txt': "Put your images or logos here."
}

# Create folders and files
for filepath, content in files.items():
    full_path = os.path.join(project_name, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

# Create zip
zip_name = f'{project_name}.zip'
with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, _, filenames in os.walk(project_name):
        for filename in filenames:
            filepath = os.path.join(root, filename)
            zipf.write(filepath, os.path.relpath(filepath, project_name))

print(f'ZIP file created: {zip_name}')
```

**Instructions:**

1. Save the script locally.
2. Run `python create_catherinex_zip.py`.
3. The script will create `CatherineX.zip` in the same folder.
4. Open the ZIP — it contains the full GitHub-ready structure ready for Render deployment.

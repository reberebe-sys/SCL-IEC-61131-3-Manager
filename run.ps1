# Script para iniciar el sistema SCL Manager

Write-Host "Iniciando Backend (FastAPI)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; python -m venv venv; .\venv\Scripts\activate; pip install -r requirements.txt; python main.py"

Write-Host "Iniciando Frontend (Vite)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm install; npm run dev"

Write-Host "Sistema iniciado. Por favor, abre el enlace de Vite en tu navegador." -ForegroundColor Yellow

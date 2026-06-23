@echo off
echo Menjalankan MLflow Serve...
cd "C:\FOLDERKU\Dicoding\Membangun Sistem Machine Learning\SMSML_rangfaziii19v2\Membangun_model"
set MLFLOW_TRACKING_URI=http://127.0.0.1:5000
python -m mlflow models serve -m "runs:/0bf14733e01141f285d7d0c03a7ebe61/model" -p 5001 --env-manager local
pause

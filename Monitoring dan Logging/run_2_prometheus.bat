@echo off
echo Menyiapkan Prometheus...
cd "C:\FOLDERKU\Dicoding\Membangun Sistem Machine Learning\SMSML_rangfaziii19v2\Monitoring dan Logging"
copy prometheus.yml "C:\FOLDERKU\Dicoding\Membangun Sistem Machine Learning\prometheus-2.45.1.windows-amd64\prometheus.yml" /Y
cd "C:\FOLDERKU\Dicoding\Membangun Sistem Machine Learning\prometheus-2.45.1.windows-amd64"
echo Menjalankan Prometheus Server...
prometheus.exe --config.file=prometheus.yml
pause

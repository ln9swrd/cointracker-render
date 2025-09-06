@echo off
echo 🚀 GitHub에 코드 업로드 중...

cd /d D:\Claude\render-deploy

echo 📁 현재 파일들:
dir

echo 🔗 GitHub 저장소 연결 중...
git remote remove origin 2>nul
git remote add origin https://github.com/ln9swrd/cointracker-render.git

echo 📤 GitHub에 업로드 중...
git branch -M main
git push -u origin main

echo ✅ GitHub 업로드 완료!
echo 이제 Render.com에서 배포를 진행하세요.
pause

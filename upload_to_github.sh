#!/bin/bash
# Render 배포를 위한 GitHub 업로드 스크립트

echo "🚀 GitHub에 코드 업로드 중..."

# 현재 디렉토리 확인
pwd

# 파일 확인
echo "📁 현재 파일들:"
ls -la

# GitHub 저장소 연결 (ln9swrd 계정용)
echo "🔗 GitHub 저장소 연결 중..."
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/ln9swrd/cointracker-render.git

# 브랜치를 main으로 변경
git branch -M main

# GitHub에 푸시
echo "📤 GitHub에 업로드 중..."
git push -u origin main

echo "✅ GitHub 업로드 완료!"
echo "이제 Render.com에서 배포를 진행하세요."

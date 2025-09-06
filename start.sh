#!/usr/bin/env bash
# Render 시작 스크립트
uvicorn main:app --host 0.0.0.0 --port $PORT

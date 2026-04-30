@echo off
setlocal
cd /d %~dp0
if not defined PORT set PORT=5445
if not defined HOST set HOST=0.0.0.0
node server.js

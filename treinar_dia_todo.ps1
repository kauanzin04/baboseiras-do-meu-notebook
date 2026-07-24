Set-Location "C:\COISAS COISADAS DO VSCODE"

& ".\.venv\Scripts\python.exe" ".\train.py" `
  --vocab "vocab_clean.json" `
  --checkpoint "checkpoint_clean.pth" `
  --best-checkpoint "checkpoint_clean_best.pth" `
  --max-steps 10000000 `
  --time-limit-hours 12 `
  --save-every 200 `
  --sample-every 1000 `
  --log-every 20

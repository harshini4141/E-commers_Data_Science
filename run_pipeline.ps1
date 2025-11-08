# run_pipeline.ps1 — helper script to run the full pipeline and create a submission ZIP

# 1) (Optional) Create and activate a virtual environment
# & 'C:/Users/nirma/AppData/Local/Programs/Python/Python313/python.exe' -m venv .venv
# . .\.venv\Scripts\Activate.ps1

# 2) Install dependencies
& 'C:/Users/nirma/AppData/Local/Programs/Python/Python313/python.exe' -m pip install -r 'requirements_file.txt'

# 3) Run the pipeline
& 'C:/Users/nirma/AppData/Local/Programs/Python/Python313/python.exe' main_script.py

# 4) Package report and code into a ZIP (exclude large data if desired)
$zipName = "submission_project.zip"
if (Test-Path $zipName) { Remove-Item $zipName }
Compress-Archive -Path .\* -DestinationPath $zipName
Write-Host "Created $zipName"
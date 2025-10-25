# PowerShell script to copy all files from Docker container to host

Write-Host "Copying all files from /app/pipeline to results folder..." -ForegroundColor Green

# Copy entire pipeline folder contents
docker cp video-game-container:/app/pipeline/. ./results/

Write-Host "All files copied to customer-analytics/results/" -ForegroundColor Green

# List copied files
Write-Host "`nFiles copied:" -ForegroundColor Cyan
Get-ChildItem ./results/ | Format-Table Name, Length -AutoSize

# Stop and remove container
Write-Host "`nStopping and removing container..." -ForegroundColor Yellow
docker stop video-game-container
docker rm video-game-container

Write-Host "Done! Container cleaned up." -ForegroundColor Green
Write-Host "`nAll results are now in the 'results' folder." -ForegroundColor Cyan

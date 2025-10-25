#!/bin/bash

# Copy all generated outputs from container to host
echo "Copying results from container to host..."

# Copy CSV files
docker cp video-game-container:/app/pipeline/data_raw.csv ./results/
docker cp video-game-container:/app/pipeline/data_preprocessed.csv ./results/

# Copy insight text files
docker cp video-game-container:/app/pipeline/insight1.txt ./results/
docker cp video-game-container:/app/pipeline/insight2.txt ./results/
docker cp video-game-container:/app/pipeline/insight3.txt ./results/

# Copy visualization
docker cp video-game-container:/app/pipeline/summary_plot.png ./results/

# Copy clustering results
docker cp video-game-container:/app/pipeline/clusters.txt ./results/

echo "All results copied to customer-analytics/results/"

# Stop and remove container
echo "Stopping and removing container..."
docker stop video-game-container
docker rm video-game-container

echo "Done! Container cleaned up."

# Use Python 3.11 slim as base image
FROM python:3.11-slim

# Install required Python packages
RUN pip install --no-cache-dir pandas numpy matplotlib seaborn scikit-learn scipy requests

# Create working directory
RUN mkdir -p /app/pipeline/

# Copy all project scripts to container
COPY ingest.py /app/pipeline/
COPY preprocess.py /app/pipeline/
COPY analytics.py /app/pipeline/
COPY visualize.py /app/pipeline/
COPY cluster.py /app/pipeline/

# Set working directory
WORKDIR /app/pipeline/

# Start interactive bash shell
CMD ["/bin/bash"]

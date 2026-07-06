#!/bin/bash

echo "============================================"
echo "   Attendance Pipeline Started"
echo "   Date: $(date)"
echo "============================================"

cd /home/$(whoami)/attedence/pipeline

echo "[INFO] Running ETL script..."
python3 etl.py

if [ $? -eq 0 ]; then
    echo "[INFO] ETL completed successfully."
else
    echo "[ERROR] ETL failed. Exiting."
    exit 1
fi

echo "============================================"
echo "   Attendance Pipeline Completed"
echo "   Date: $(date)"
echo "============================================"


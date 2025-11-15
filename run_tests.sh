#!/bin/bash
echo "Running automation tests..."
pytest --html=reports/report.html --self-contained-html

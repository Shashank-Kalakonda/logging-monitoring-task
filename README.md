# Logging and Monitoring Task

## Overview
This project demonstrates basic application logging and monitoring using Flask, Bash scripting, log rotation, and cron jobs.

## Components

### Flask Application
- Generates application logs
- Writes logs to app.log

### Log Rotation
- Rotates logs into:
  - app.log.1
  - app.log.2
  - app.log.3

### Metrics Collection
Collects:

- CPU Usage
- Memory Usage
- Disk Usage

### Cron Job

Runs metrics collection every minute:

* * * * * /home/shashank/logging-monitoring-task/metrics.sh

## Screenshots

Located in screenshots folder.

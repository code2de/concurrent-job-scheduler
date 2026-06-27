# Concurrent Job Scheduler

A Python-based concurrent job scheduler demonstrating multithreading, rate limiting, and producer-consumer architecture.

## Features

- Multi-threaded job processing
- Thread-safe queue using `queue.Queue`
- Token Bucket rate limiting
- Graceful worker shutdown
- Unit tests with `pytest`

## Project Structure

```
concurrent-job-scheduler/
├── scheduler.py
├── limiter.py
├── worker.py
├── mock_service.py
├── run.py
├── requirements.txt
├── README.md
└── tests/
    └── test_limiter.py
```

## Installation

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python run.py
```

## Run Tests

```bash
pytest
```

## Architecture

```
Jobs
  │
  ▼
Queue
  │
  ▼
Worker Threads
  │
  ▼
Rate Limiter
  │
  ▼
Mock External Service
```

## Technologies

- Python 3
- threading
- queue
- pytest

## Concepts Demonstrated

- Producer-Consumer Pattern
- Multithreading
- Synchronization with Locks
- Rate Limiting (Token Bucket)
- Thread-safe Queues
- Graceful Shutdown
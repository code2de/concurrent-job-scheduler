import queue

from limiter import RateLimiter
from mock_service import MockService
from worker import Worker


class JobScheduler:
    """
    Coordinates workers, the job queue, and the rate limiter.
    """

    def __init__(self, num_workers: int, rate_limit: int):
        self.job_queue = queue.Queue()
        self.limiter = RateLimiter(rate_limit)
        self.service = MockService()

        self.workers = [
            Worker(
                worker_id=i + 1,
                job_queue=self.job_queue,
                limiter=self.limiter,
                service=self.service,
            )
            for i in range(num_workers)
        ]

    def start(self) -> None:
        """Start all worker threads."""
        for worker in self.workers:
            worker.start()

    def submit_jobs(self, jobs) -> None:
        """Add jobs to the queue."""
        for job in jobs:
            self.job_queue.put(job)

    def wait_for_completion(self) -> None:
        """Wait until all jobs are processed."""
        self.job_queue.join()

    def shutdown(self) -> None:
        """Stop all workers gracefully."""
        # Send one sentinel per worker
        for _ in self.workers:
            self.job_queue.put(None)

        self.job_queue.join()

        for worker in self.workers:
            worker.join()
import queue
import threading

from limiter import RateLimiter
from mock_service import MockService


class Worker(threading.Thread):
    """
    Worker thread that processes jobs from a shared queue.
    """

    def __init__(
        self,
        worker_id: int,
        job_queue: queue.Queue,
        limiter: RateLimiter,
        service: MockService,
    ):
        super().__init__(daemon=True)
        self.worker_id = worker_id
        self.job_queue = job_queue
        self.limiter = limiter
        self.service = service

    def run(self) -> None:
        while True:
            job = self.job_queue.get()

            # Sentinel value to stop the worker
            if job is None:
                self.job_queue.task_done()
                break

            self.limiter.acquire()

            print(f"Worker {self.worker_id} picked Job {job}")

            self.service.process(job)

            self.job_queue.task_done()
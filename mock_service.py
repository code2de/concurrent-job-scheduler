import random
import time


class MockService:
    """
    Simulates an external API call.
    """

    def process(self, job_id: int) -> None:
        print(f"Processing Job {job_id}...")

        # Simulate network/API latency
        time.sleep(random.uniform(0.2, 0.8))

        print(f"Finished Job {job_id}")
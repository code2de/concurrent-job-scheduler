from scheduler import JobScheduler


def main():
    # Create scheduler with 3 worker threads
    # and a rate limit of 2 jobs per second
    scheduler = JobScheduler(
        num_workers=3,
        rate_limit=2,
    )

    scheduler.start()

    # Submit 10 sample jobs
    jobs = list(range(1, 11))
    scheduler.submit_jobs(jobs)

    # Wait until all jobs are processed
    scheduler.wait_for_completion()

    # Gracefully stop all workers
    scheduler.shutdown()

    print("\nAll jobs completed successfully.")


if __name__ == "__main__":
    main()
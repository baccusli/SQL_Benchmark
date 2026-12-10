import time
import statistics

def benchmark_query(
    connection,
    query,
    warm_up=5,
    repetitions=30
):

    cursor = connection.cursor()

    # Warm up (not measured)

    for _ in range(warm_up):
        cursor.execute(query)
        cursor.fetchall()

    execution_times = []

    for _ in range(repetitions):
        start = time.perf_counter()

        cursor.execute(query)
        cursor.fetchall()

        end = time.perf_counter()

        execution_times.append((end - start) * 1000)  # to ms

    return {
        "times": execution_times,
        "mean": statistics.mean(execution_times),
        "median": statistics.median(execution_times),
        "stdev": statistics.stdev(execution_times)
    }
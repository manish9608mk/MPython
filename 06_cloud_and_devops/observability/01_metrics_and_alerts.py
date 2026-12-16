"""Local metrics example using synthetic observations.

Counter: cumulative count. Gauge: instantaneous value. Histogram:
counts observations into buckets, useful for approximate quantiles.
A latency percentile from raw samples differs from a histogram estimate.
A service-level indicator (SLI) measures behavior; an SLO is a target.
Avoid unbounded labels such as user IDs or full URLs.
"""
from bisect import bisect_left
from collections import Counter
from math import ceil

class Metrics:
    def __init__(self):
        self.requests = Counter()
        self.latencies = []
        self.buckets = [50,100,250,500]
        self.bucket_counts = [0]*(len(self.buckets)+1)

    def record(self, status, milliseconds):
        if not 100 <= status <= 599 or milliseconds < 0:
            raise ValueError("Invalid observation")
        self.requests[status//100] += 1
        # Raw samples only for this bounded demonstration.
        self.latencies.append(milliseconds)
        self.bucket_counts[bisect_left(self.buckets,milliseconds)] += 1

    def report(self):
        total = sum(self.requests.values())
        if not total:
            return {"requests":0,"error_rate":None,"p95_ms":None}
        ordered = sorted(self.latencies)
        return {"requests":total,"error_rate":self.requests[5]/total,
                "p95_ms":ordered[ceil(0.95*total)-1]}

if __name__ == "__main__":
    m = Metrics()
    assert m.report()["error_rate"] is None
    for status,ms in [(200,40),(200,60),(503,200),(200,120)]:
        m.record(status,ms)
    assert m.report() == {"requests":4,"error_rate":0.25,"p95_ms":200}
    assert m.bucket_counts == [1,1,2,0,0]
    # An operational alarm needs a meaningful time window/minimum sample
    # size and routing; this threshold is only an illustrative calculation.
    assert m.report()["error_rate"] > 0.05
    print("Synthetic metrics checks passed")

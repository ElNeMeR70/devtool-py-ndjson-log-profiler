import unittest
from core import analyze_ndjson

class TestLogProfiler(unittest.TestCase):
    def test_aggregation(self):
        logs = "\n".join([
            '{"level":"info","latency_ms":10}',
            '{"level":"error","msg":"DB conn 12 failed","latency_ms":250}',
            '{"level":"error","msg":"DB conn 99 failed","latency_ms":300}',
        ])
        res = analyze_ndjson(logs)
        self.assertEqual(res["levels"]["ERROR"], 2)
        self.assertEqual(res["top_errors"][0]["pattern"], "DB conn <N> failed")
        self.assertEqual(res["top_errors"][0]["count"], 2)

if __name__ == "__main__":
    unittest.main()

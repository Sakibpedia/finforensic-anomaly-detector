from finforensic_anomaly_detector.detector import analyze

def test_flags_outlier():
    rows = [{"amount": 10}, {"amount": 11}, {"amount": 12}, {"amount": 10000}]
    result = analyze(rows)
    assert result["count"] == 1 and result["flagged"][0]["index"] == 3

def test_empty_input():
    assert analyze([])["count"] == 0

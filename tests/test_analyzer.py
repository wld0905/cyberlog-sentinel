from src.analyzer import analyze_logs

def test_analyze_logs():
    result = analyze_logs("logs/sample_logs.txt")
    assert isinstance(result, dict)
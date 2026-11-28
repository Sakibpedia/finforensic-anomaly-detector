"""Desktop GUI launcher for Transaction Anomaly Detector."""

from finforensic_core.gui import launch
from finforensic_anomaly_detector.detector import analyze

if __name__ == "__main__":
    launch("Transaction Anomaly Detector", analyze, db_path="finforensic-anomaly-detector-cases.db")

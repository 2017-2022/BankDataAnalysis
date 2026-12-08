"""Project configuration, paths, and dataset availability checks."""

from dataclasses import dataclass
from pathlib import Path

APP_NAME = "BankDataAnalysis"
APP_TITLE = "银行营销数据分析与认购预测系统"
DEFAULT_PORT = 8004
HEALTHCHECK_PATH = "/_stcore/health"
MIN_ROC_AUC = 0.75

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class ProjectPaths:
    """Resolved filesystem paths for datasets and model artifacts."""

    root: Path
    data_dir: Path
    train_csv: Path
    test_csv: Path
    model_dir: Path
    model_file: Path
    metadata_file: Path


def get_project_paths(root: Path | None = None) -> ProjectPaths:
    """Build standard project paths relative to the given root directory."""
    base = Path(root) if root is not None else PROJECT_ROOT
    data_dir = base / "data"
    model_dir = base / "models"
    return ProjectPaths(
        root=base,
        data_dir=data_dir,
        train_csv=data_dir / "train.csv",
        test_csv=data_dir / "test.csv",
        model_dir=model_dir,
        model_file=model_dir / "subscribe_model.joblib",
        metadata_file=model_dir / "feature_metadata.json",
    )


def validate_data_files(paths: ProjectPaths) -> dict[str, bool]:
    """Return existence status for expected training and test CSV files."""
    return {
        "train_exists": paths.train_csv.is_file(),
        "test_exists": paths.test_csv.is_file(),
    }

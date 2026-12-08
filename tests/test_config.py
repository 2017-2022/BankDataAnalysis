"""Unit tests for project configuration and path helpers."""

from pathlib import Path

from src.config import (
    APP_NAME,
    DEFAULT_PORT,
    HEALTHCHECK_PATH,
    MIN_ROC_AUC,
    get_project_paths,
    validate_data_files,
)


def test_constants_match_project_spec() -> None:
    assert APP_NAME == "BankDataAnalysis"
    assert DEFAULT_PORT == 8004
    assert HEALTHCHECK_PATH == "/_stcore/health"
    assert MIN_ROC_AUC == 0.75


def test_get_project_paths_resolves_expected_files(tmp_path: Path) -> None:
    paths = get_project_paths(tmp_path)

    assert paths.root == tmp_path
    assert paths.train_csv == tmp_path / "data" / "train.csv"
    assert paths.test_csv == tmp_path / "data" / "test.csv"
    assert paths.model_file == tmp_path / "models" / "subscribe_model.joblib"
    assert paths.metadata_file == tmp_path / "models" / "feature_metadata.json"


def test_validate_data_files_handles_present_and_missing(tmp_path: Path) -> None:
    paths = get_project_paths(tmp_path)
    missing_status = validate_data_files(paths)
    assert missing_status == {"train_exists": False, "test_exists": False}

    paths.data_dir.mkdir(parents=True)
    paths.train_csv.write_text("id,age\n1,30\n", encoding="utf-8")

    partial_status = validate_data_files(paths)
    assert partial_status == {"train_exists": True, "test_exists": False}


def test_default_project_data_files_exist() -> None:
    paths = get_project_paths()
    status = validate_data_files(paths)
    assert status["train_exists"] is True
    assert status["test_exists"] is True

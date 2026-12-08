"""Streamlit web application entry point for BankDataAnalysis."""

import streamlit as st

from src.config import APP_TITLE, get_project_paths, validate_data_files


def render_overview_page() -> None:
    """Render initial placeholder status for analytics and online prediction."""
    paths = get_project_paths()
    status = validate_data_files(paths)

    st.title(APP_TITLE)
    st.caption("基于银行定期存款营销数据集的交互式分析与认购预测平台")

    tab_analysis, tab_predict = st.tabs(["数据分析", "在线预测"])

    with tab_analysis:
        st.subheader("银行营销数据交互分析")
        if status["train_exists"]:
            st.success(f"训练数据集已就绪: {paths.train_csv.name}")
        else:
            st.warning("未检测到训练数据集 data/train.csv")
        st.info("数据分析交互看板将在 US-2 模块中接入。")

    with tab_predict:
        st.subheader("客户认购意愿在线预测")
        st.info("离线模型训练与点选式在线预测系统将在 US-3 / US-4 模块中接入。")


def main() -> None:
    """Configure Streamlit page and render application."""
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    render_overview_page()


if __name__ == "__main__":
    main()

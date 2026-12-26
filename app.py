from src.config import CATALOG_CSV, EMB_NPY
from src.search import search
from src.ui import reset_query
import streamlit as st


FEATURE_LABELS = {
    "type": "Тип трубы",
    "diameter": "Диаметр, мм",
    "thickness": "Толщина стенки, мм",
    "steel": "Марка стали",
    "standard": "Стандарт",
}


def format_feature(value):
    return "Не найдено" if value is None else str(value)


def main():
    st.set_page_config(
        page_title="Поиск труб",
        page_icon="🔎",
        layout="wide",
    )
    st.title("Поиск подходящих труб")
    st.write(
        "Введите наименование из запроса клиента — система найдёт "
        "три наиболее похожие позиции в историческом каталоге."
    )

    with st.sidebar:
        st.header("О системе")
        st.write("Поиск использует локальный каталог и гибридное ранжирование.")
        st.caption(
            "Результаты — подсказки, а не автоматическое подтверждение "
            "технической взаимозаменяемости."
        )

    with st.form("tube_search"):
        query = st.text_area(
            "Наименование трубы",
            placeholder="Например: Труба бесшовная 89х8 К52",
            height=100,
            key="query_input",
        )
        search_column, reset_column = st.columns(2)
        with search_column:
            submitted = st.form_submit_button(
                "Найти варианты", type="primary", key="search_submit"
            )
        with reset_column:
            st.form_submit_button(
                "сброс", on_click=reset_query, key="reset_submit"
            )

    if not submitted:
        return
    if not query.strip():
        st.warning("Введите наименование трубы.")
        return

    missing_files = [
        path.name for path in (CATALOG_CSV, EMB_NPY) if not path.is_file()
    ]
    if missing_files:
        st.error(
            "Не найдены файлы поискового индекса: "
            f"{', '.join(missing_files)}. Восстановите их в папке artifacts "
            "из комплекта проекта."
        )
        return

    with st.spinner("Ищем подходящие позиции..."):
        results, query_features = search(query.strip(), top_k=3)

    st.subheader("Распознанные характеристики")
    feature_columns = st.columns(len(FEATURE_LABELS))
    for column, (key, label) in zip(feature_columns, FEATURE_LABELS.items()):
        column.metric(label, format_feature(query_features[key]))

    st.subheader("Топ-3 результата")
    st.caption(
        "Оценка — внутренний балл ранжирования, а не вероятность совпадения. "
        "Косинусное сходство показано отдельно."
    )
    if not results:
        st.info("По этому запросу кандидаты не найдены.")
        return

    for rank, result in enumerate(results, start=1):
        with st.container(border=True):
            heading, cosine = st.columns([4, 1])
            heading.markdown(f"**{rank}. {result['replacement']}**")
            cosine.metric("Косинусное сходство", f"{result['cosine']:.1%}")
            st.caption(f"Оценка ранжирования: {result['score'] * 100:.1f}%")

            if result["reasons"]:
                for reason in result["reasons"]:
                    if reason.startswith("ПРАВИЛО ТЗ:"):
                        st.warning(reason)
                    else:
                        st.write(f"- {reason}")
            else:
                st.write("Причины ранжирования не выделены.")


if __name__ == "__main__":
    main()

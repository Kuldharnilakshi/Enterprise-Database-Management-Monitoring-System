
import streamlit as st
import mysql.connector
import plotly.express as px

from database.connection import get_connection
from config.db_config import DB_CONFIG


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Database Monitoring Dashboard",
    page_icon="🗄️",
    layout="wide"
)


# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    h1 {
        color: #172554;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 10px;
        border: 1px solid #e5e7eb;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------

def fetch_data(query, values=None):
    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, values or ())
        return cursor.fetchall()

    except mysql.connector.Error as error:
        st.error(f"Database query failed: {error}")
        return None

    finally:
        if cursor:
            cursor.close()

        connection.close()


# ---------------------------------
# FETCH MYSQL SERVER STATUS
# ---------------------------------

def get_server_status():

    status_data = fetch_data("SHOW GLOBAL STATUS")

    if status_data is None:
        return None

    return {
        item["Variable_name"]: item["Value"]
        for item in status_data
    }


def get_server_variable(name):

    result = fetch_data(
        "SHOW GLOBAL VARIABLES WHERE Variable_name = %s",
        (name,)
    )

    if result:
        return result[0]["Value"]

    return "N/A"


# ---------------------------------
# DATABASE STORAGE DETAILS
# ---------------------------------


def get_database_storage():

    query = """
    SELECT
        TABLE_NAME AS table_name,
        TABLE_ROWS AS table_rows,
        ROUND((DATA_LENGTH + INDEX_LENGTH) / 1024 / 1024, 2)
            AS size_mb,
        ROUND(DATA_LENGTH / 1024 / 1024, 2)
            AS data_mb,
        ROUND(INDEX_LENGTH / 1024 / 1024, 2)
            AS index_mb
    FROM information_schema.tables
    WHERE TABLE_SCHEMA = %s
    ORDER BY (DATA_LENGTH + INDEX_LENGTH) DESC
    """

    result = fetch_data(query, (DB_CONFIG["database"],))

    if result:
        return [
            {key.lower(): value for key, value in row.items()}
            for row in result
        ]

    return result



# ---------------------------------
# QUERY PERFORMANCE
# ---------------------------------

def get_query_performance():

    query = """
    SELECT
        DIGEST_TEXT AS query_text,
        COUNT_STAR AS execution_count,
        ROUND(AVG_TIMER_WAIT / 1000000000, 3)
            AS avg_time_ms,
        ROUND(SUM_TIMER_WAIT / 1000000000, 3)
            AS total_time_ms,
        SUM_ROWS_EXAMINED AS rows_examined
    FROM performance_schema.events_statements_summary_by_digest
    WHERE DIGEST_TEXT IS NOT NULL
    ORDER BY SUM_TIMER_WAIT DESC
    LIMIT 10
    """

    return fetch_data(query)


# ---------------------------------
# DASHBOARD HEADER
# ---------------------------------

st.title("🗄️ Database Monitoring Dashboard")

st.caption(
    f"Monitoring MySQL Database: {DB_CONFIG['database']}"
)

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

st.divider()


# ---------------------------------
# CONNECTION STATUS
# ---------------------------------

connection = get_connection()

if connection:

    st.success("Database Connected Successfully!")

    connection.close()

    status = get_server_status()

    if status is None:
        st.error("Unable to retrieve MySQL server status.")
        st.stop()

else:

    st.error("Database Connection Failed!")
    st.stop()


# ---------------------------------
# SERVER METRICS
# ---------------------------------

uptime = int(status.get("Uptime", 0))
active_connections = int(status.get("Threads_connected", 0))
max_connections = int(get_server_variable("max_connections"))
total_queries = int(status.get("Questions", 0))
slow_queries = int(status.get("Slow_queries", 0))
max_used_connections = int(status.get("Max_used_connections", 0))


# Convert uptime into hours, minutes and seconds

hours = uptime // 3600
minutes = (uptime % 3600) // 60
seconds = uptime % 60

uptime_display = f"{hours}h {minutes}m {seconds}s"


# ---------------------------------
# METRICS DISPLAY
# ---------------------------------

st.subheader("📊 Database Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Database Status",
    "Connected"
)

col2.metric(
    "Active Connections",
    active_connections
)

col3.metric(
    "Server Uptime",
    uptime_display
)

col4.metric(
    "Total Queries",
    f"{total_queries:,}"
)

col5, col6, col7 = st.columns(3)

col5.metric(
    "Maximum Connections",
    max_connections
)

col6.metric(
    "Peak Connections",
    max_used_connections
)

col7.metric(
    "Slow Queries",
    slow_queries
)

st.divider()


# ---------------------------------
# STORAGE MONITORING
# ---------------------------------

st.subheader("💾 Database Storage Monitoring")

table_data = get_database_storage()

if table_data:

    total_size = sum(
        float(row["size_mb"] or 0)
        for row in table_data
    )

    total_tables = len(table_data)

    st.metric(
        "Total Database Storage",
        f"{total_size:.2f} MB"
    )

    st.metric(
        "Total Tables",
        total_tables
    )

    storage_chart = px.bar(
        table_data,
        x="table_name",
        y="size_mb",
        title="Table-wise Storage Usage",
        labels={
            "table_name": "Table Name",
            "size_mb": "Storage (MB)"
        },
        color="size_mb",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(
        storage_chart,
        use_container_width=True
    )

    st.write("### Table Storage Details")

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("No table storage information available.")


st.divider()


# ---------------------------------
# CONNECTION MONITORING
# ---------------------------------

st.subheader("🔌 Connection Monitoring")

connection_usage = (
    (active_connections / max_connections) * 100
    if max_connections > 0 else 0
)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Connection Usage",
        f"{connection_usage:.2f}%"
    )

    st.progress(
        min(connection_usage / 100, 1.0)
    )

with col2:

    st.metric(
        "Maximum Connections Used",
        max_used_connections
    )


st.divider()


# ---------------------------------
# QUERY PERFORMANCE MONITORING
# ---------------------------------

st.subheader("⚡ Query Performance Monitoring")

try:

    performance_data = get_query_performance()

    if performance_data:

        st.write("### Top 10 Queries by Total Execution Time")

        st.dataframe(
            performance_data,
            use_container_width=True,
            hide_index=True
        )

        performance_chart = px.bar(
            performance_data,
            x="avg_time_ms",
            y="query_text",
            orientation="h",
            title="Average Query Execution Time",
            labels={
                "avg_time_ms": "Average Time (ms)",
                "query_text": "SQL Query"
            }
        )

        st.plotly_chart(
            performance_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No query performance information available."
        )

except mysql.connector.Error:

    st.warning(
        "Query performance monitoring is unavailable. "
        "Check MySQL Performance Schema settings and permissions."
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "Enterprise Database Management & Monitoring System | "
    "Built using Python, Streamlit and MySQL"
)

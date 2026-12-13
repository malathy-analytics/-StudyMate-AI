import sqlite3


def get_connection():
    return sqlite3.connect("studymate.db")


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS topic_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            score REAL NOT NULL,
            total REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS app_stats (
            id INTEGER PRIMARY KEY,
            material_count INTEGER DEFAULT 0,
            answered_count INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO app_stats
        (id, material_count, answered_count)
        VALUES (1, 0, 0)
    """)

    connection.commit()
    connection.close()


def save_score(topic, score, total=10):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO topic_scores (topic, score, total)
        VALUES (?, ?, ?)
    """, (topic, score, total))

    connection.commit()
    connection.close()


def get_topic_performance():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT topic, score, id
        FROM topic_scores
        ORDER BY id ASC
    """)

    rows = cursor.fetchall()
    connection.close()

    topic_data = {}

    for topic, score, record_id in rows:
        main_topic = topic.split(" (")[0].strip()

        if main_topic not in topic_data:
            topic_data[main_topic] = {
                "scores": [],
                "latest_score": score,
                "latest_id": record_id
            }

        topic_data[main_topic]["scores"].append(score)

        if record_id > topic_data[main_topic]["latest_id"]:
            topic_data[main_topic]["latest_score"] = score
            topic_data[main_topic]["latest_id"] = record_id

    results = []

    for topic, data in topic_data.items():
        average = sum(data["scores"]) / len(data["scores"])

        results.append((
            topic,
            round(average, 1),
            round(data["latest_score"], 1),
            len(data["scores"])
        ))

    return results


def get_weak_topics():
    return [
        (topic, average)
        for topic, average, latest, attempts in get_topic_performance()
        if average < 6
    ]


def get_overall_average():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT AVG(score) FROM topic_scores")
    result = cursor.fetchone()[0]

    connection.close()

    return round(result, 1) if result is not None else 0


def increment_material_count():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE app_stats
        SET material_count = material_count + 1
        WHERE id = 1
    """)

    connection.commit()
    connection.close()


def increment_answered_count():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE app_stats
        SET answered_count = answered_count + 1
        WHERE id = 1
    """)

    connection.commit()
    connection.close()


def get_app_stats():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT material_count, answered_count
        FROM app_stats
        WHERE id = 1
    """)

    result = cursor.fetchone()
    connection.close()

    return result
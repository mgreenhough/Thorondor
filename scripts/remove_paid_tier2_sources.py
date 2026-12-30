import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from source_policy import is_free_rss_source


DB_PATH = sys.argv[1] if len(sys.argv) > 1 else '/opt/thorondor/thorondor.db'

FREE_REPLACEMENTS = [
    ('DefenseScoop', 'https://defensescoop.com/feed/', 'rss'),
    ('Interesting Engineering', 'https://interestingengineering.com/feed', 'rss'),
]


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    paid_sources = [
        dict(row)
        for row in conn.execute(
            "SELECT id, name, url FROM sources WHERE source_type = 'rss'"
        ).fetchall()
        if not is_free_rss_source(dict(row))
    ]

    for source in paid_sources:
        articles_deleted = conn.execute(
            'DELETE FROM articles WHERE source = ?',
            (source['name'],),
        ).rowcount
        conn.execute('DELETE FROM sources WHERE id = ?', (source['id'],))
        print(
            f"Removed paid source {source['name']} "
            f"({source['url']}): {articles_deleted} articles deleted"
        )

    for name, url, source_type in FREE_REPLACEMENTS:
        conn.execute(
            '''
            INSERT INTO sources (name, url, source_type)
            VALUES (?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                url = excluded.url,
                source_type = excluded.source_type,
                is_active = 1
            ''',
            (name, url, source_type),
        )

    conn.commit()
    conn.close()
    print('Paid Tier 2 sources removed; free replacements enabled.')


if __name__ == '__main__':
    main()

"""Temporary OpenCodeReview smoke-test fixture. Not intended to be merged."""

import sqlite3


def find_user(connection: sqlite3.Connection, username: str):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return connection.execute(query).fetchall()


# Temporary smoke-test revision.

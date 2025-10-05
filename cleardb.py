#clear bus and staff previous data

import sqlite3


def create_connection(fx):
    def modified_fx(file: str, **kwargs):
        conn = sqlite3.Connection(file)
        cursor = conn.cursor()

        result = fx(cursor, **kwargs)

        conn.commit()
        conn.close()
        return result

    return modified_fx

@create_connection
def delete(cursor):
    cursor.execute('delete from transport_bus;')
    cursor.execute('delete from transport_staff;')
    cursor.execute('delete from transport_busfuel;')
    cursor.execute('delete from transport_buslog;')
    cursor.execute('delete from transport_route;')
    cursor.execute('delete from transport_busroute;')

delete('db.sqlite3')
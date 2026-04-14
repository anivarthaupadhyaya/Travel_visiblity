from backend.db import get_connection

def add_tracking(shipment_id, location, status):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO Tracking_Log (shipment_id, timestamp, location, status_update)
    VALUES (%s, NOW(), %s, %s)
    """

    cursor.execute(query, (shipment_id, location, status))
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Tracking updated"}
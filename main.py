"""Cartelera de eventos con exportacion iCalendar."""
from datetime import datetime
def a_ical(evento):
    f=datetime.fromisoformat(evento["fecha"]).strftime("%Y%m%dT%H%M%S")
    return f"BEGIN:VEVENT\nSUMMARY:{evento['nombre']}\nDTSTART:{f}\nLOCATION:{evento['lugar']}\nEND:VEVENT"
if __name__=="__main__":
    print(a_ical({"nombre":"REVCEMBER","fecha":"2026-12-18T21:00","lugar":"Crystal Antro and Dance"}))

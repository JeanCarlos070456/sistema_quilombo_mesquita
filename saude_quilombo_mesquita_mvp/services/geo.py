from typing import Tuple, Optional

def validar_coords(lat: Optional[float], lon: Optional[float]) -> Optional[Tuple[float,float]]:
    if lat is None or lon is None:
        return None
    try:
        lat = float(lat); lon = float(lon)
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            return (lat, lon)
    except:
        return None
    return None

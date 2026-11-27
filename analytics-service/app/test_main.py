from fastapi.testclient import TestClient
from app.main import app, occupancy, rental_yield, distance_km
client=TestClient(app)
def test_occupancy(): assert occupancy(20,15)==75.0
def test_occupancy_invalid():
    try: occupancy(10,11)
    except ValueError: pass
    else: raise AssertionError('should reject occupied > total')
def test_yield(): assert rental_yield(5_000_000,25_000)['gross_yield_percent']==6.0
def test_distance_same_point(): assert distance_km(12,77,12,77)==0
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_occupancy_api(): assert client.post('/analytics/occupancy',json={'total_units':10,'occupied_units':8}).json()['occupancy_percent']==80.0
def test_bad_occupancy_api(): assert client.post('/analytics/occupancy',json={'total_units':10,'occupied_units':11}).status_code==422
def test_yield_api(): assert client.post('/analytics/rental-yield',json={'property_value':1000000,'monthly_rent':10000}).json()['gross_yield_percent']==12.0

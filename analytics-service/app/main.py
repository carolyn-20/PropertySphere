from math import radians, sin, cos, sqrt, atan2
from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
app = FastAPI(title="PropertySphere Analytics", version="1.0.0", description="Property analytics and location-aware search")
class OccupancyInput(BaseModel): total_units: int = Field(gt=0); occupied_units: int = Field(ge=0)
class YieldInput(BaseModel): property_value: float = Field(gt=0); monthly_rent: float = Field(ge=0); annual_expenses: float = Field(ge=0, default=0)
class PropertyPoint(BaseModel): id: str; name: str; latitude: float; longitude: float; monthly_rent: float = Field(ge=0)
def occupancy(total:int, occupied:int)->float:
    if total<=0: raise ValueError("total_units must be greater than zero")
    if occupied<0 or occupied>total: raise ValueError("occupied_units must be between 0 and total_units")
    return round(occupied/total*100,2)
def rental_yield(value:float,rent:float,expenses:float=0)->dict:
    if value<=0 or rent<0 or expenses<0: raise ValueError("Value must be positive and rent/expenses cannot be negative")
    gross=rent*12/value*100; net=(rent*12-expenses)/value*100
    return {"gross_yield_percent":round(gross,2),"net_yield_percent":round(net,2),"annual_rent":round(rent*12,2),"annual_net_income":round(rent*12-expenses,2)}
def distance_km(lat1:float,lon1:float,lat2:float,lon2:float)->float:
    radius=6371.0; dlat=radians(lat2-lat1); dlon=radians(lon2-lon1)
    a=sin(dlat/2)**2+cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return round(radius*2*atan2(sqrt(a),sqrt(1-a)),3)
@app.get('/health')
def health(): return {"status":"ok","service":"analytics"}
@app.post('/analytics/occupancy')
def occupancy_endpoint(data:OccupancyInput):
    if data.occupied_units>data.total_units: raise HTTPException(422,"occupied_units cannot exceed total_units")
    return {"occupancy_percent":occupancy(data.total_units,data.occupied_units),"vacant_units":data.total_units-data.occupied_units}
@app.post('/analytics/rental-yield')
def yield_endpoint(data:YieldInput): return rental_yield(data.property_value,data.monthly_rent,data.annual_expenses)
@app.post('/search/nearby')
def nearby(lat:float=Query(ge=-90,le=90),lon:float=Query(ge=-180,le=180),radius_km:float=Query(ge=0,le=500),properties:list[PropertyPoint]=[]):
    result=[]
    for p in properties:
        d=distance_km(lat,lon,p.latitude,p.longitude)
        if d<=radius_km: result.append({**p.model_dump(),"distance_km":d})
    return sorted(result,key=lambda x:x['distance_km'])
@app.post('/analytics/arrears')
def arrears_endpoint(records:list[dict]):
    total=sum(max(0,float(r.get('due',0))-float(r.get('paid',0))) for r in records)
    return {"arrears_total":round(total,2),"accounts_in_arrears":sum(float(r.get('due',0))>float(r.get('paid',0)) for r in records)}

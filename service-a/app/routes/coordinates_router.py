from fastapi import APIRouter
from shared.models.coordinate_model import Location,IP
from requests import request 

router = APIRouter(prefix="/coordinates", tags=["coordinates"])



@router.get("/")
async def read_coordinates(ip: IP):
    try:    
        response_ip = await request("GET", f"http://ip-api.com/json/{ip.ip_address}")
    
        json_response = response_ip.json()

        location = Location(coordinate=(json_response["lat"], json_response["lon"]),ip=ip)
        created_response = await request("POST", "http://service-b:8080/process_coordinate", json=location.model_dump())
        if(created_response.status_code != 200):
            return {"error": "Failed to process coordinate in service B"}
        
        return {"message": "Coordinates endpoint","data": location.model_dump(exclude={"ip"})}
    except Exception as e:
      return {"error": str(e)}


    
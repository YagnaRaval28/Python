from pydantic import BaseModel
class Address(BaseModel):
    city:str
    state:str
    pin:str
class patient(BaseModel):
    name:str
    age:int
    address:Address

address_dict={"city":"Bangalore","state":"Karnataka","pin":"560001"}
address1=Address(**address_dict)
patient_info={'name':'Yagna','age':21,'address':address1}
patient1=patient(**patient_info)    

temp=patient1.model_dump()

# to include only specific fields in the output
temp=patient1.model_dump(include={'name','address'})
# to exclude specific fields from the output
temp=patient1.model_dump(include={'name','address'})
print(temp)
print(type(temp))
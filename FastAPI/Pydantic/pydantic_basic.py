from pydantic import BaseModel,AnyUrl,Field,field_validator,EmailStr,model_validator,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=30,title="Name of the patient",description="Give the Name of the patient in less than 30 characters")]
    email:EmailStr
    linkdin_url:AnyUrl
    age:int=Field(gt=0,lt=150)
    height:Annotated[float,Field(gt=0,strict=True)]
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Optional[bool] = False # Setting default value for optional field
    allergies:Annotated[Optional[List[str]],Field(default=None,max_length=100)] 
    contact_detail:Dict[str,str]

    @computed_field
    @property
    def calculate_bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi


    @model_validator(mode="after")
    def validate_emergencey_contact(cls,value):
        if value.age>60 and 'emergency_contact' not in value.contact_detail:
            raise ValueError("Emergency contact is required for patients over 60 years old")
        return value

    @field_validator('name')
    @classmethod
    def name_validator(cls,name):
        return name.title()
    

    @field_validator('email')
    @classmethod
    def email_validator(cls,email):
        valid_domains=['hdfc.com','icici.com']
        domain_name=email.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f"Email domain must be one of the following: {', '.join(valid_domains)}")
        

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.linkdin_url)
    print(patient.weight)
    print('BMI:',patient.calculate_bmi)
    print('Inserted patient data successfully')

patient_info={'name':'Yagna','email':'yagna@hdfc.com','linkdin_url':'https://www.linkedin.com/in/yagna','age':21,'height':1.75,'weight':69,'married':False,'allergies':['dust'],'contact_detail':{'phone':'1598645321'}}   

patient1=Patient(**patient_info)
insert_patient_data(patient1)
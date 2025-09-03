from typing import List, Dict, Optional, Union
from pydantic import BaseModel, Field, ConfigDict


class SECFilingsBase(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="ignore"
    )

class AddressInfo(BaseModel):
    street1: Optional[str]
    street2: Optional[str]
    city: Optional[str]
    stateOrCountry: Optional[str]
    zipCode: Optional[str]
    stateOrCountryDescription: Optional[str]
    isForeignLocation: Optional[int]
    foreignStateTerritory: Optional[str]
    country: Optional[str]
    countryCode: Optional[str]

class CompanyAddresses(BaseModel):
    mailing: AddressInfo
    business: AddressInfo

class FormerNames(SECFilingsBase):
    name: str
    from_date: str = Field(alias="from")
    to_date: str = Field(alias="to")

class FilingInfo(BaseModel):
    accessionNumber: str
    filingDate: Optional[str]
    reportDate: Optional[str]
    acceptanceDateTime: Optional[str]
    act: Optional[str]
    form: str
    fileNumber: Optional[str]
    filmNumber: Optional[str]
    items: Optional[str]
    core_type: str
    size: int
    isXBRL: int
    isInlineXBRL: int
    primaryDocument: str
    primaryDocDescription: Optional[str]

class CIKFiles(BaseModel):
    name: str
    filingCount: int
    filingFrom: str
    filingTo: str

class Filings(BaseModel):
    recent: List[FilingInfo]
    files: List[CIKFiles]

class CompanyInfo(SECFilingsBase):
    cik: str
    entityType: str
    sic: str
    sicDescription: str
    ownerOrg: Optional[str]
    insiderTransactionForOwnerExists: int
    insiderTransactionForIssuerExists: int
    name: str
    tickers: Optional[List[str]]
    exchanges: Optional[List[str]]
    ein: str
    lei: Optional[str]
    description: str
    website: str
    investorWebsite: str
    category: str
    fiscalYearEnd: Optional[str]
    stateOfIncorporation: str
    stateOfIncorporationDescription: str
    addresses: CompanyAddresses
    phone: Optional[str]
    flags: Optional[str]
    formerNames: Optional[List[FormerNames]]
    filings: Filings

from .client import SECClient
from .models.recent_docs import CompanyInfo
from enum import Enum
from logger import setup_logger

logger = setup_logger(__name__)


class FormNames(Enum):
    TENK = "10-K"
    TENQ = "10-Q"
    EIGHTK = "8-K"


class RecentDocuments:
    def __init__(self, cik: str):
        self.cik = cik

    def retrieve_documents(self):
        client = SECClient()
        endpoint = f"/submissions/CIK{self.cik}.json"
        data = client.get_json(endpoint)
        return data
    
    def index_recent_filings(self, data_dict: dict):
        filings = data_dict['filings']['recent']
        num_items = len(next(iter(filings.values())))

        reindexed = [
            {key: filings[key][i] for key in filings}
            for i in range(num_items)
        ]

        data_dict["filings"]["recent"] = reindexed

        return CompanyInfo.model_validate(data_dict)
    
    def list_recent_filings(self):
        data = self.retrieve_documents()
        recent_filings = self.index_recent_filings(data)
        return recent_filings
    

class DocumentSearch:
    def __init__(self, cik: str, form_type: FormNames, recent = True):
        self.cik = cik
        self.form_type = form_type.value
        self.recent = recent

    def search_documents(self):
        try:
            retriever = RecentDocuments(self.cik)
            data = retriever.list_recent_filings()
            if self.recent:
                filtered = [filing for filing in data.filings.recent if filing.form == self.form_type][0]
                logger.info(f"Filtered accession number: {filtered.accessionNumber}, report date: {filtered.reportDate}")
            else:
                filtered = [filing for filing in data.filings.files if filing.form == self.form_type]
                logger.info(f"Found {len(filtered)} documents of type {self.form_type}")
            return filtered
        except Exception as e:
            logger.error(f"Error in search_documents: {e}")
            return None
from ..client import SECClient

import re
import html
from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from logger import setup_logger

logger = setup_logger(__name__)

class AccessionParser:
    def __init__(self, cik: str, accession_no: str, client: SECClient):
        self.cik = str(int(cik)).zfill(10)
        self.accession_no = accession_no
        self.client = client
        self.base_url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{self.accession_no.replace("-", "")}"


    def fetch_document_index(self) -> str:
        try:
            url = f"{self.base_url}/{self.accession_no}-index-headers.htm"
            logger.info(f"Fetching document index from {url}")
            return self.client.get_text(url)
        except Exception as e:
            logger.error(f"Error fetching document index: {e}")
            return ""

    def fetch_full_submission_text(self) -> str:
        try:
            url = f"{self.base_url}/{self.accession_no}.txt"
            logger.info(f"Fetching full submission text from {url}")
            return self.client.get_text(url)
        except Exception as e:
            logger.error(f"Error fetching full submission text: {e}")
            return ""

    def fetch_primary_document(self, doc_name: str) -> str:
        try:
            url = f"{self.base_url}/{doc_name}"
            logger.info(f"Fetching primary document {doc_name} from {url}")
            return self.client.get_text(url)
        except Exception as e:
            logger.error(f"Error fetching primary document {doc_name}: {e}")
            return ""


class BaseFilingParser(ABC):
    """Abstract base class for parsing SEC filings. Used for non-xml filings like 10-K and 10-Q."""
    def __init__(self, raw_text: str, file_type: Optional[str] = None):
        self.raw_text = raw_text
        self.documents = []
        self.cleaned_doc = ""
        self.sections = {}
        self.file_type = file_type

    def extract_documents(self):
        self.documents = re.findall(r"<DOCUMENT>(.*?)</DOCUMENT>", self.raw_text, re.DOTALL | re.IGNORECASE)

    @abstractmethod
    def get_primary_document(self):
        """Implemented by child classes — e.g., looks for TYPE 10-K"""
        pass

    def clean_document(self, doc: str) -> str:
        # Remove tags and decode HTML entities
        text = re.sub(r"<[^>]+>", "", doc)
        return html.unescape(text).strip()

    def normalize_whitespace(self, text: str) -> str:
        return re.sub(r'\s+', ' ', text).strip()

    @abstractmethod
    def extract_items(self):
        """Implemented by child class — how to extract and label sections."""
        pass

    def parse_all(self):
        try:
            self.extract_documents()
            primary_doc = self.get_primary_document()
            if not primary_doc:
                raise ValueError("Primary document not found.")
            self.cleaned_doc = self.clean_document(primary_doc)
            self.extract_items()
            return self.sections
        except Exception as e:
            logger.error(f"Error in parse_all: {e}")
            return {}
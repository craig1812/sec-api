from pydoc import doc
import re
import html
from .filing_parser import BaseFilingParser
from logger import setup_logger

logger = setup_logger(__name__)

class TenKTenQParser(BaseFilingParser):
    def get_primary_document(self):
        try:
            for doc in self.documents:
                if re.search(r"<TYPE>\s*(10-K|10-Q)", doc, re.IGNORECASE):
                    logger.info(f"Found primary {self.file_type} document.")
                    return doc
        except Exception as e:
            logger.error(f"Error in get_primary_document: {e}")
        return None

    def extract_items(self):
        pattern = r'(?i)(item\s+(\d+[a-z]?)\.?\s+)(.*?)(?=item\s+\d+[a-z]?\.|\Z)'
        matches = re.findall(pattern, self.cleaned_doc, re.DOTALL)

        try:
            for item_label, number, content in matches:
                number = number.upper()
                item_label_clean = html.unescape(item_label).strip()
                content_clean = html.unescape(content).strip()

                # Avoid cases like "BusinessCompany" by forcing space
                if not content_clean.startswith(" "):
                    content_clean = " " + content_clean

                full_text = self.normalize_whitespace(item_label_clean + content_clean)
                self.sections[number] = {
                    "form": self.file_type.value,
                    "item": number,
                    "name": item_label_clean,
                    "text": full_text
                }
            logger.info(f"Extracted {len(self.sections)} items from {self.file_type} document.")

        except Exception as e:
            logger.error(f"Error in extract_items: {e}")


# class TenQParser(BaseFilingParser):
#     def get_primary_document(self):
#         try:
#             for doc in self.documents:
#                 if re.search(r"<TYPE>\s*10-Q", doc, re.IGNORECASE):
#                     logger.info("Found primary 10-Q document.")
#                     return doc
#         except Exception as e:
#             logger.error(f"Error in get_primary_document: {e}")
#         return None

#     def extract_items(self):
#         pattern = r'(?i)(item\s+(\d+[a-z]?)\.?\s+)(.*?)(?=item\s+\d+[a-z]?\.|\Z)'
#         matches = re.findall(pattern, self.cleaned_doc, re.DOTALL)

#         try:
#             for item_label, number, content in matches:
#                 number = number.upper()
#                 item_label_clean = html.unescape(item_label).strip()
#                 content_clean = html.unescape(content).strip()

#                 # Avoid cases like "BusinessCompany" by forcing space
#                 if not content_clean.startswith(" "):
#                     content_clean = " " + content_clean

#                 full_text = self.normalize_whitespace(item_label_clean + content_clean)
#                 self.sections[number] = {
#                     "item": number,
#                     "name": item_label_clean,
#                     "text": full_text
#                 }
#             logger.info(f"Extracted {len(self.sections)} items from 10-Q document.")
            
#         except Exception as e:
#             logger.error(f"Error in extract_items: {e}")            
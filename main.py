
from SEC.recent_docs import DocumentSearch, FormNames
from SEC.parsers.filing_parser import AccessionParser
from SEC.client import SECClient


from SEC.parsers.tenk_parser import TenKTenQParser


if __name__ == "__main__":
    cik_unpadded = "723531"  # Example CIK
    cik = str(int(cik_unpadded)).zfill(10)
    form_name = FormNames.TENK
    # 0000320193
    # accession_number = "0000320193-24-000123"

    ## Get recent 10-K accession number
    searcher = DocumentSearch(cik=cik, form_type=form_name, recent=True)
    results = searcher.search_documents()
    accession_number = results.accessionNumber

    ## Fetch 10-K document
    a = AccessionParser(cik=cik, accession_no=accession_number, client=SECClient())
    tenk_text = a.fetch_full_submission_text()
    
    ## Parse 10-K document
    parser = TenKTenQParser(tenk_text, file_type=form_name)
    sections = parser.parse_all()
    # print(sections)
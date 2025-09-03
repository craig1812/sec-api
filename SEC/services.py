import requests
import json
from SEC.models.recent_docs import CompanyInfo

HEADERS = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36',
            'From': 'your-email@example.com'
        }


class SECRetrieval:
    def __init__(self, headers: dict, cik: str):
        self.headers = headers
        self.cik = cik
    
    def retrieve_sec_submissions(self):
        url = f"https://data.sec.gov/submissions/CIK{self.cik}.json"
        raw_string = requests.get(url=url, headers=self.headers)
        unescaped = raw_string.text.encode().decode('unicode_escape')
        data = json.loads(unescaped)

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
        data = self.retrieve_sec_submissions()
        recent_filings = self.index_recent_filings(data)
        return recent_filings


if __name__ == '__main__':
    sec_data = SECRetrieval(headers=HEADERS, cik="0001438823")
    print(sec_data.list_recent_filings().model_dump_json(indent=2))
    # data = sec_data.list_recent_filings()
    # for x in data.filings.recent:
    #     print(x.form, x.accessionNumber)
# arxiv-scraper

Searches arXiv, downloads the papers it finds, and summarises them with a language model.

```bash
pip install -r requirements.txt
cd agentic-webscraping/scrapy/arxiv_spider

scrapy crawl arxiv_coordi -a query="retrieval augmented"   # queue the 50 newest matches
scrapy crawl pdf_spider                                    # download the next 10 PDFs
scrapy crawl html_spider                                   # save the web versions, where arXiv has one

python abs_sumry.py                                        # summarise an abstract from the queue
python pdf_sumry.py                                        # summarise a PDF on your computer
```

The queue is a small database, `papers.db`, that remembers what has been downloaded. Files go to `downloads/`.
Requests are spaced out to be polite to arXiv: about 5 seconds apart for PDFs and 10 for the rest.

The two summary scripts read a `.env` file:

```
MODEL_NAME=                  # any OpenRouter model id
OPENROUTER_API_KEY_ONE=      # used by abs_sumry.py
OPENROUTER_API_KEY_TWO=      # used by pdf_sumry.py
DB_PATH=papers.db
```

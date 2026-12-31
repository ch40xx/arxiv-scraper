import scrapy
import sqlite3


class PDFItem(scrapy.Item):
    paper_id = scrapy.Field()
    title = scrapy.Field()
    file_urls = scrapy.Field()


class ArxivPDFSpider(scrapy.Spider):
    name = "pdf_spider"

    allowed_domains = ["arxiv.org", "export.arxiv.org"]

    custom_settings = {
        "ITEM_PIPELINES": {
            "arxiv_spider.pipelines.ArxivSpiderPipeline": 300,
        },
        "FILES_STORE": "downloads/arxiv_pdfs",
        "DOWNLOAD_DELAY": 5,
        "CONCURRENT_REQUESTS": 2,
        "ROBOTSTXT_OBEY": False,
    }

    def open_spider(self):
        self.conn = sqlite3.connect("papers.db")
        
    async def start(self):

        self.open_spider()
        rows = self.conn.execute("""
            SELECT paper_id, title, pdf_url
            FROM paper_queue
            WHERE pdf_fetched = 0
            LIMIT 10
            """).fetchall()

        self.logger.info(f"Found {len(rows)} PDFs to download.")

        for paper_id, title, pdf_url in rows:
            # The files pipeline downloads file_urls itself
            yield PDFItem(paper_id=paper_id, title=title, file_urls=[pdf_url])

    def closed(self, reason):
        if hasattr(self, 'conn'):
            self.conn.close()
            self.logger.info("Database connection closed.")

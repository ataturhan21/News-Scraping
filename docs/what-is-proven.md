# What is proven

Each claim this project makes, with its proof. The tests are in [`tests`](https://github.com/ataturhan21/News-Scraping/tree/main/tests), and [GitHub Actions](https://github.com/ataturhan21/News-Scraping/actions/workflows/regression.yml) runs them. "Start check" is `./start.sh`, whose output is on the [demo page](index.md).

| Claim | Proof | State |
| --- | --- | --- |
| The search link holds the keywords, dates and category | Start check, step 1; `test_search_url.py` | proven |
| Article text is read from 2 page layouts | Start check, step 2; `test_article_content.py`: `test_primary_selector_preserves_paragraphs`, `test_fallback_selector` | proven |
| Failed downloads are refused, and each request stops after 30 seconds | Start check, step 2; `test_article_content.py`: `test_http_error_is_not_parsed_as_news`, `test_download_has_timeout_and_checks_status` | proven |
| The saved tables hold 11,117 articles from 2014 to 2022, 11,106 with full text | Start check, step 3: counted from the files | proven |
| Search results and detailed tables hold the same links in the same order | Start check, step 3: compared for all 9 years | proven |
| Running the analysis cell again does not add duplicate answers, and rows without text make no paid call | `test_nlp_cell.py` | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| The notebook collects new articles from today's website | A recorded live run; the site may have changed since the saved runs | not proven |
| The saved tables hold every article of the period | A count from the news site to compare with | not proven |
| The analysis answers in `outputs/with nlp analysis` are correct | A checked sample; the model behind them was retired on 2024-01-04 | not proven |
| The analysis section runs today | It calls a retired model and needs a paid key | not proven |

# News Scraping: recorded run

This project collects Turkish news search results, takes the text out of each article page, and saves tables. This is the real output of 1 command, `./start.sh`. It works offline: the 3 sample pages are made up, and the news site is not contacted.

```text
1. Search link for the notebook's example, page 1:
   https://www.hurriyet.com.tr/arama/#/?page=1&key=saldırı%20şiddet%20yaralama&order=Yeniden%20Eskiye&where=hurriyet&how=Article&or=saldırı%20şiddet%20yaralama&startDate=01/01/2016&finishDate=31/12/2016&platform=hurriyet&mainCategory=/gundem/&isDetail=true
2. Article text from 3 sample pages:
   current page layout: Örnek haber. / İkinci paragraf.
   older page layout:   Eski sayfa düzeni.
   missing page:        refused (HTTP 404), nothing saved
3. Saved datasets (murder news, 1 file per year):
   2014:   593 articles,   592 with full text
   2015:   613 articles,   611 with full text
   2016: 1,282 articles, 1,278 with full text
   2017: 1,379 articles, 1,378 with full text
   2018: 1,561 articles, 1,559 with full text
   2019: 1,613 articles, 1,612 with full text
   2020: 1,223 articles, 1,223 with full text
   2021: 1,261 articles, 1,261 with full text
   2022: 1,592 articles, 1,592 with full text
OK: 3 sample pages handled and 11,117 saved articles checked, 11,106 with full text
```

"Full text" means that the saved row has article text. The counts come from the files in [`outputs`](https://github.com/ataturhan21/News-Scraping/tree/main/outputs). The source articles belong to their publishers.

## Run it yourself

```bash
git clone https://github.com/ataturhan21/News-Scraping.git
cd News-Scraping
./start.sh
```

It needs [uv](https://docs.astral.sh/uv/getting-started/installation/), which fetches Python and 2 libraries. To collect new articles, use the [notebook](https://github.com/ataturhan21/News-Scraping/blob/main/News%20Scraping.ipynb) with Chrome.

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/News-Scraping)

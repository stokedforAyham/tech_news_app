import typer

app = typer.Typer(help="Run Bites.ai pipeline stages.")


@app.command()
def fetch():
    """Run RSS fetching stage."""
    from bites_ai.fetcher.fetch_rss import main as fetch_rss
    fetch_rss()


@app.command()
def scrape():
    """Run article scraping stage."""
    from bites_ai.scraper.scrape_articles import main as scrape_articles
    scrape_articles()


@app.command()
def summarize():
    """Run AI summarization stage."""
    from bites_ai.summarizer.summarize_articles import main as summarize_articles
    summarize_articles()


@app.command()
def all():
    """Run the entire 3-stage pipeline in order."""
    fetch()
    scrape()
    summarize()


if __name__ == "__main__":
    app()

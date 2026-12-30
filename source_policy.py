from urllib.parse import urlparse


# These domains require paid access for the source's full reporting.
PAID_RSS_DOMAINS = {
    'technologyreview.com',
    'www.technologyreview.com',
    'economist.com',
    'www.economist.com',
    'ft.com',
    'www.ft.com',
    'bloomberg.com',
    'www.bloomberg.com',
    'wsj.com',
    'www.wsj.com',
    'nytimes.com',
    'www.nytimes.com',
    'washingtonpost.com',
    'www.washingtonpost.com',
    'wired.com',
    'www.wired.com',
    'newyorker.com',
    'www.newyorker.com',
    'breakingdefense.com',
    'www.breakingdefense.com',
    'defensenews.com',
    'www.defensenews.com',
    'defenseone.com',
    'www.defenseone.com',
    'janes.com',
    'www.janes.com',
}

PAID_RSS_DOMAIN_SUFFIXES = tuple({
    domain[4:] if domain.startswith('www.') else domain
    for domain in PAID_RSS_DOMAINS
})


def is_free_rss_source(source):
    """Return whether an RSS source is allowed by the free-source policy."""
    url = source.get('url', '')
    try:
        host = urlparse(url).hostname or ''
    except (AttributeError, TypeError, ValueError):
        host = ''

    host = host.lower()
    return not any(
        host == domain or host.endswith('.' + domain)
        for domain in PAID_RSS_DOMAIN_SUFFIXES
    )

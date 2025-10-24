import feedparser
d = feedparser.parse('https://www.microsoft.com/en-us/research/feed/')
print(d.entries[0].title)
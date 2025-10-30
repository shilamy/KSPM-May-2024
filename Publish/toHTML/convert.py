import markdown

with open('Publish/StatistikProduktionsStödet.md', 'r') as f:
    text = f.read()
    html = markdown.markdown(text)

with open('Publish/StatistikProduktionsStödet2.html', 'w') as f:
    f.write(html)
def on_post_page(output, page, config):
    for item in config.nav:
        for title, url in item.items():
            if url.startswith("https://"):
                output = output.replace(f'href="{url}"', f'href="{url}" target="_blank" rel="noopener" aria-label="{title} (opens in a new tab)"')
    return output

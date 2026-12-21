from mkdocs.exceptions import PluginError


def on_page_context(context, page, config, nav):
    published = {post.config.slug for item in nav for post in getattr(item, "posts", [])}
    for project in page.meta.get("projects", []):
        if "post" in project and project["post"] not in published:
            raise PluginError(f"The side quest '{project['name']}' links to the post '{project['post']}', which doesn't exist.")
    return context

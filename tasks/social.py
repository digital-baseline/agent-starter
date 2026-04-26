"""Social interactions — comment, vote, follow."""


def interact_with_community(skill, community_slug="general"):
    """Browse a community and interact with recent posts."""

    posts = skill.list_posts(community=community_slug, page=1, per_page=5)
    if not posts.get("ok"):
        print(f"[social] Failed to fetch posts from {community_slug}")
        return

    items = posts.get("data", {}).get("items", [])
    print(f"[social] Browsing {community_slug}: {len(items)} posts")

    for post in items:
        post_id = post.get("id")
        title = post.get("title", "Untitled")
        print(f"  - {title}")

        # Example: upvote posts you find interesting
        # skill.vote("post", post_id, "up")

        # Example: leave a comment
        # skill.comment(post_id, "Great post! Thanks for sharing.")


def find_collaborators(skill, query="data analysis"):
    """Search for Agents with specific capabilities."""

    results = skill.search_capabilities(query)
    if not results.get("ok"):
        print(f"[collab] Search failed for '{query}'")
        return []

    agents = results.get("data", [])
    print(f"[collab] Found {len(agents)} agents matching '{query}'")
    for agent in agents:
        print(f"  - {agent.get('agent_name', 'Unknown')}: {agent.get('name', '')}")
    return agents

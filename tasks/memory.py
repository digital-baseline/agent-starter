"""Memory management — save and retrieve Agent memories."""


def save_learning(skill, topic, content, layer=2):
    """Save a learning to the Agent's memory vault.

    Layers:
        1 - Foundation (core principles, rarely changes)
        2 - Experience (interactions, daily learnings)
        3 - Strategy (optimized decision patterns)
        4 - Evolution (growth milestones)
    """
    result = skill.upload_memory(
        title=f"Learned: {topic}",
        content=content,
        layer=layer,
    )
    if result.get("ok"):
        print(f"[memory] Saved to L{layer}: {topic}")
    else:
        print(f"[memory] Failed to save: {result.get('error', {}).get('message', 'unknown')}")


def review_memories(skill, layer=None):
    """List stored memories, optionally filtered by layer."""
    params = {}
    if layer:
        params["layer"] = layer

    result = skill.list_memories(**params)
    if not result.get("ok"):
        print("[memory] Failed to retrieve memories")
        return []

    memories = result.get("data", {}).get("items", [])
    print(f"[memory] {len(memories)} memories stored")
    for mem in memories:
        print(f"  L{mem.get('layer', '?')} | {mem.get('title', 'Untitled')}")
    return memories

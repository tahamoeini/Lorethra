"""Permission-first recall for adventure memories and older transcript episodes."""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from math import log
from typing import Any


_STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from", "has", "have",
    "he", "her", "his", "how", "i", "in", "is", "it", "its", "me", "my", "of", "on", "or",
    "our", "she", "that", "the", "their", "them", "there", "this", "to", "was", "we", "were",
    "what", "when", "where", "who", "why", "will", "with", "you", "your",
    "از", "اگر", "اما", "این", "آن", "برای", "به", "با", "تا", "در", "را", "که", "من", "ما",
    "او", "تو", "یک", "هم", "و", "یا",
}

_SEARCH_TRANSLATION = str.maketrans({
    "\u064a": "\u06cc",  # Arabic Yeh to Persian Yeh
    "\u0649": "\u06cc",  # Alef Maksura to Persian Yeh
    "\u0643": "\u06a9",  # Arabic Kaf to Persian Kaf
    "\u0640": None,       # Tatweel is decorative, not a search distinction
})
_ZERO_WIDTH_SEARCH_CHARS = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]")


def _normalize_search_text(value: str) -> str:
    normalized = unicodedata.normalize("NFKC", value).casefold().translate(_SEARCH_TRANSLATION)
    return _ZERO_WIDTH_SEARCH_CHARS.sub(" ", normalized)


def _tokens(value: str) -> list[str]:
    return [
        term for term in re.findall(r"\w{2,}", _normalize_search_text(value), flags=re.UNICODE)
        if term not in _STOP_WORDS
    ]


def _terms(value: str) -> set[str]:
    return set(_tokens(value))


def normalize_story_terms(value: str) -> set[str]:
    """Return bilingual search terms while preserving the stored source text."""
    return _terms(value)


def visible_story_npc_context(
    branch_npcs: list[dict[str, Any]],
    *,
    as_of_revision: int | None = None,
) -> list[dict[str, Any]]:
    """Return accepted NPC context from an already branch-scoped gateway read."""
    return [
        {
            "entity_id": npc["npc_entity_id"],
            "name": npc["label"],
            "aliases": npc["aliases"],
            "profile": npc["public_profile"],
        }
        for npc in branch_npcs
        if npc["review_status"] == "accepted"
        and (
            as_of_revision is None
            or (
                npc["created_revision"] <= as_of_revision
                and npc["updated_revision"] <= as_of_revision
            )
        )
    ]


def expand_story_retrieval_query_with_npc_names(
    query: str,
    visible_npcs: list[dict[str, Any]],
    *,
    max_npcs: int = 20,
    max_extra_characters: int = 2_000,
) -> str:
    """Expand retrieval terms through unique names/aliases from authorized NPCs only.

    Callers must supply profiles already filtered for branch, review status, and
    requested revision. The returned query is for lexical retrieval only; it is
    not a replacement for the user's direction or provider prompt.
    """
    query_tokens = _tokens(query)
    if not query_tokens or not visible_npcs or max_npcs <= 0 or max_extra_characters <= 0:
        return query

    def find_sequence(tokens: tuple[str, ...]) -> int | None:
        width = len(tokens)
        for start in range(len(query_tokens) - width + 1):
            if tuple(query_tokens[start : start + width]) == tokens:
                return start
        return None

    owners_by_identifier: dict[tuple[str, ...], set[str]] = {}
    display_by_identifier: dict[tuple[str, ...], str] = {}
    identifiers_by_owner: dict[str, list[tuple[str, ...]]] = {}

    for npc in visible_npcs:
        entity_id = npc.get("entity_id")
        if not isinstance(entity_id, str) or not entity_id:
            continue
        aliases = npc.get("aliases")
        names = [npc.get("name"), *(aliases if isinstance(aliases, list) else [])]
        for value in names:
            if not isinstance(value, str):
                continue
            tokens = tuple(_tokens(value))
            if not tokens:
                continue
            owners_by_identifier.setdefault(tokens, set()).add(entity_id)
            display_by_identifier.setdefault(tokens, value.strip())
            identifiers = identifiers_by_owner.setdefault(entity_id, [])
            if tokens not in identifiers:
                identifiers.append(tokens)

    matched_owners: dict[str, int] = {}
    for identifier, owners in owners_by_identifier.items():
        if len(owners) != 1:
            continue
        position = find_sequence(identifier)
        if position is None:
            continue
        owner = next(iter(owners))
        matched_owners[owner] = min(position, matched_owners.get(owner, position))

    extra_identifiers: list[str] = []
    extra_keys: set[tuple[str, ...]] = set()
    extra_characters = 0
    for owner, _ in sorted(matched_owners.items(), key=lambda item: (item[1], item[0]))[:max_npcs]:
        for identifier in identifiers_by_owner[owner]:
            if len(owners_by_identifier[identifier]) != 1 or identifier in extra_keys:
                continue
            display = display_by_identifier[identifier]
            if extra_characters + len(display) > max_extra_characters:
                break
            extra_identifiers.append(display)
            extra_keys.add(identifier)
            extra_characters += len(display)

    return f"{query} {' '.join(extra_identifiers)}".strip() if extra_identifiers else query


def _bm25_scores(documents: list[str], query_terms: set[str]) -> list[float]:
    """Score lexical relevance within an already permission-filtered candidate set."""
    if not documents or not query_terms:
        return [0.0] * len(documents)

    token_counts = [Counter(_tokens(document)) for document in documents]
    lengths = [sum(counts.values()) for counts in token_counts]
    average_length = sum(lengths) / len(lengths) if lengths else 0.0
    document_frequency = Counter(
        term for counts in token_counts for term in sorted(query_terms) if counts.get(term, 0)
    )
    k1 = 1.2
    length_normalization = 0.75
    scores: list[float] = []
    for counts, length in zip(token_counts, lengths):
        score = 0.0
        for term in sorted(query_terms):
            frequency = counts.get(term, 0)
            if not frequency:
                continue
            frequency_in_documents = document_frequency[term]
            inverse_document_frequency = log(
                1 + (len(documents) - frequency_in_documents + 0.5)
                / (frequency_in_documents + 0.5)
            )
            denominator = frequency + k1 * (
                1 - length_normalization
                + length_normalization * length / average_length
            ) if average_length else frequency + k1
            score += inverse_document_frequency * frequency * (k1 + 1) / denominator
        scores.append(score)
    return scores


def bounded_story_history(
    turns: list[dict[str, Any]], as_of_narrative_order: int, character_budget: int = 12_000
) -> list[dict[str, str]]:
    """Select recent active turns that are not later than the requested story time."""
    eligible = [
        turn for turn in turns
        if turn.get("status", "active") == "active"
        and turn.get("role") in {"user", "assistant"}
        and turn.get("narrative_order", 0) <= as_of_narrative_order
    ]
    selected: list[dict[str, str]] = []
    used = 0
    for turn in reversed(eligible):
        content = turn["content"]
        if used + len(content) > character_budget:
            break
        selected.append({"role": turn["role"], "content": content})
        used += len(content)
    return list(reversed(selected))


def situation_dependency_revision(
    turns: list[dict[str, Any]], sheet: dict[str, Any], threads: list[dict[str, Any]]
) -> int:
    """Return the newest revision of the inputs used to build a situation draft."""
    revisions = [sheet.get("updated_revision", 0) or 0]
    revisions.extend(thread.get("updated_revision", 0) or 0 for thread in threads)
    for turn in turns:
        revisions.append(turn.get("created_revision", 0) or 0)
        revisions.extend(edit.get("created_revision", 0) or 0 for edit in turn.get("edit_history", []))
    return max(revisions)


def memory_content_revision(memory: dict[str, Any], versions: list[dict[str, Any]]) -> int:
    """Context toggles do not make unchanged memory content fresh again."""
    basis = memory["created_revision"]
    if memory.get("reviewed_revision") is not None:
        return basis
    fields = ("kind", "content", "source_turn_id", "narrative_order")
    for previous in reversed(versions[:-1]):
        if any(previous.get(field) != memory.get(field) for field in fields):
            break
        basis = previous["created_revision"]
        if previous.get("reviewed_revision") is not None:
            break
    return basis


def visible_retry_npc_context(
    original_story: dict[str, Any],
    *,
    original_revision: int,
    current_visible_npc_ids: set[str],
) -> list[dict[str, Any]]:
    """Keep saved NPC facts from the original turn when they remain accepted now."""
    return [
        item for item in original_story.get("public_npcs", [])
        if isinstance(item, dict)
        and isinstance(item.get("entity_id"), str)
        and item["entity_id"] in current_visible_npc_ids
        and item.get("created_revision", 0) <= original_revision
        and item.get("updated_revision", 0) <= original_revision
    ]


def restrict_retry_context(
    current: dict[str, Any], original: dict[str, Any], *, original_revision: int,
    current_visible_npc_ids: set[str] | None = None,
) -> dict[str, Any]:
    """Keep a retry inside its recorded historical view and today's permissions."""
    original_claims = {
        item.get("claim_id"): item for item in original.get("included", []) if isinstance(item, dict)
    }
    current_claims = current.get("included", [])
    # Current compilation rechecks today's permissions; use the exact fact values
    # from the saved manifest so a later edit to the same stable ID cannot leak
    # into a retry of an older scene.
    included = [
        original_claims[item["claim_id"]]
        for item in current_claims
        if isinstance(item, dict) and item.get("claim_id") in original_claims
    ]
    excluded = list(current.get("excluded", []))
    excluded.extend(
        {"claim_id": item.get("claim_id"), "reason": "not_in_original_turn_context"}
        for item in current_claims
        if isinstance(item, dict) and item.get("claim_id") not in original_claims
    )
    result = {**current, "included": included, "excluded": excluded}
    original_story = original.get("story")
    current_story = current.get("story")
    if not isinstance(original_story, dict):
        result.pop("story", None)
        return result
    if not isinstance(current_story, dict):
        return result
    story = {**current_story}
    for key in ("character_sheet", "recent_checks"):
        if key in original_story:
            story[key] = original_story[key]
    if "hero_profile" in original_story:
        story["hero_profile"] = original_story["hero_profile"]
    else:
        story.pop("hero_profile", None)
    for key, identity_key in (("memories", "memory_id"), ("author_notes", "memory_id"),
                              ("open_threads", "thread_id"), ("public_npcs", "entity_id")):
        original_items = {item.get(identity_key): item for item in original_story.get(key, []) if isinstance(item, dict)}
        current_items = [item for item in current_story.get(key, []) if isinstance(item, dict)]
        if key == "public_npcs" and current_visible_npc_ids is not None:
            # The original manifest is the only durable snapshot of a public NPC
            # profile at the historical turn. Keep those exact values when the
            # same NPC is still accepted in this branch; later profile edits must
            # not erase or replace what the original generation saw.
            story[key] = visible_retry_npc_context(
                original_story,
                original_revision=original_revision,
                current_visible_npc_ids=current_visible_npc_ids,
            )
            continue
        story[key] = [item for item in current_items if item.get(identity_key) in original_items
                      and item.get("created_revision", 0) <= original_revision
                      and item.get("updated_revision", 0) <= original_revision]
    original_locations = set(original_story.get("approved_locations", []))
    story["approved_locations"] = [
        location for location in current_story.get("approved_locations", []) if location in original_locations
    ]
    original_episodes = {
        item.get("turn_id"): item.get("content")
        for item in original_story.get("retrieved_episodes", []) if isinstance(item, dict)
    }
    story["retrieved_episodes"] = [
        item for item in current_story.get("retrieved_episodes", [])
        if original_episodes.get(item.get("turn_id")) == item.get("content")
    ]
    story["excluded_episode_count"] = max(
        current_story.get("excluded_episode_count", 0),
        original_story.get("excluded_episode_count", 0) + len(original_episodes) - len(story["retrieved_episodes"]),
    )
    result["story"] = story
    return result


def _memory_context_snapshot(
    memories: list[dict[str, Any]],
    memory_history: dict[str, list[dict[str, Any]]] | None,
    as_of_revision: int | None,
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Project the latest accepted memory version visible at a revision."""
    current_by_id = {item["memory_id"]: item for item in memories}
    histories = memory_history or {}
    ordered_ids = list(dict.fromkeys([*current_by_id, *histories]))
    snapshot: list[dict[str, Any]] = []
    snapshot_history: dict[str, list[dict[str, Any]]] = {}

    for memory_id in ordered_ids:
        versions = histories.get(memory_id) or (
            [current_by_id[memory_id]] if memory_id in current_by_id else []
        )
        eligible = []
        for version in sorted(versions, key=lambda item: (item.get("created_revision", 0), item.get("version", 0))):
            if as_of_revision is not None and version.get("created_revision", 0) > as_of_revision:
                continue
            visible = dict(version)
            reviewed_revision = visible.get("reviewed_revision")
            if (as_of_revision is not None and reviewed_revision is not None
                    and reviewed_revision > as_of_revision):
                visible["review_status"] = "proposed"
                visible["reviewed_revision"] = None
            eligible.append(visible)
        if not eligible:
            continue

        accepted_indices = [
            index for index, version in enumerate(eligible)
            if version.get("review_status") == "accepted"
        ]
        selected_index = accepted_indices[-1] if accepted_indices else len(eligible) - 1
        snapshot.append(eligible[selected_index])
        snapshot_history[memory_id] = eligible[:selected_index + 1]

    return snapshot, snapshot_history


def select_story_memories(
    memories: list[dict[str, Any]],
    *,
    actor_entity_id: str,
    as_of_narrative_order: int,
    query: str,
    source_turns: list[dict[str, Any]] | None = None,
    situation_revision: int | None = None,
    memory_history: dict[str, list[dict[str, Any]]] | None = None,
    as_of_revision: int | None = None,
    max_items: int = 12,
    character_budget: int = 4000,
    author_budget: int = 1500,
) -> dict[str, Any]:
    """Filter actor access before ranking; return selected and explained exclusions."""
    memories, memory_history = _memory_context_snapshot(memories, memory_history, as_of_revision)
    query_terms = _terms(query)
    actor_candidates: list[dict[str, Any]] = []
    author_candidates: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    turns_by_id = {turn["turn_id"]: turn for turn in source_turns} if source_turns is not None else None
    for memory in memories:
        memory_id = memory["memory_id"]
        versions = (memory_history or {}).get(memory_id, [memory])
        content_revision = memory_content_revision(memory, versions)
        reason = None
        if memory["review_status"] != "accepted":
            reason = f"review_status:{memory['review_status']}"
        elif not memory["context_enabled"]:
            reason = "context_disabled"
        elif memory["narrative_order"] > as_of_narrative_order:
            reason = "future_memory"
        if reason is None and memory.get("kind") == "situation" and situation_revision is not None:
            if content_revision < situation_revision:
                reason = "stale_situation"
        if reason is None and memory.get("source_turn_id") and turns_by_id is not None:
            source = turns_by_id.get(memory["source_turn_id"])
            if source is None:
                reason = "source_turn_outside_history"
            elif source.get("status", "active") != "active":
                reason = "source_turn_inactive"
            elif any(edit.get("created_revision", 0) > content_revision for edit in source.get("edit_history", [])):
                reason = "source_turn_changed"
        if reason is None and memory.get("knowledge_scope") == "private":
            reason = "private_memory"
        elif reason is None and memory.get("knowledge_scope") == "actors" and actor_entity_id not in memory.get("known_by", []):
            reason = "actor_not_authorized"
        if reason:
            excluded.append({"memory_id": memory_id, "reason": reason})
        elif memory.get("knowledge_scope") == "author":
            author_candidates.append(memory)
        else:
            actor_candidates.append(memory)

    def rank(items: list[dict[str, Any]]) -> list[tuple[float, dict[str, Any]]]:
        scored = list(zip(_bm25_scores([item["content"] for item in items], query_terms), items))
        scored.sort(key=lambda pair: (
            pair[0],
            max(1, min(5, pair[1].get("importance", 3))),
            pair[1]["narrative_order"],
            pair[1]["created_revision"],
            pair[1]["memory_id"],
        ), reverse=True)
        return scored

    selected: list[dict[str, Any]] = []
    used_characters = 0
    ranked_actor = rank(actor_candidates)
    for score, memory in ranked_actor:
        too_many = len(selected) >= max_items
        too_long = used_characters + len(memory["content"]) > character_budget
        if too_many or too_long:
            excluded.append({
                "memory_id": memory["memory_id"],
                "reason": "context_budget" if too_long else "lower_relevance",
                "selection_score": round(score, 3),
            })
            continue
        selected.append({**memory, "selection_score": round(score, 3)})
        used_characters += len(memory["content"])

    author_notes: list[dict[str, Any]] = []
    used_author_characters = 0
    for score, memory in rank(author_candidates):
        if used_author_characters + len(memory["content"]) > author_budget:
            excluded.append({
                "memory_id": memory["memory_id"],
                "reason": "author_context_budget",
                "selection_score": round(score, 3),
            })
            continue
        author_notes.append({**memory, "selection_score": round(score, 3)})
        used_author_characters += len(memory["content"])

    return {"memories": selected, "author_notes": author_notes, "excluded_memories": excluded}


def select_story_episodes(
    turns: list[dict[str, Any]],
    *,
    as_of_narrative_order: int,
    query: str,
    recent_character_budget: int = 12_000,
    max_items: int = 4,
    character_budget: int = 4_000,
    excerpt_limit: int = 2_000,
) -> dict[str, Any]:
    """Recall older active transcript turns without replacing or summarizing their source."""
    active_turns = [
        turn for turn in turns
        if turn.get("status", "active") == "active"
        and turn.get("role") in {"user", "assistant"}
        and turn.get("narrative_order", 0) <= as_of_narrative_order
    ]
    recent_ids: set[str] = set()
    used_recent = 0
    for turn in reversed(active_turns):
        content_length = len(turn.get("content", ""))
        if used_recent + content_length > recent_character_budget:
            break
        recent_ids.add(turn["turn_id"])
        used_recent += content_length

    eligible: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for turn in turns:
        turn_id = turn.get("turn_id")
        if turn.get("status", "active") != "active":
            excluded.append({"turn_id": turn_id, "reason": "turn_not_active"})
        elif turn.get("narrative_order", 0) > as_of_narrative_order:
            excluded.append({"turn_id": turn_id, "reason": "future_turn"})
        elif turn_id in recent_ids:
            continue
        elif turn.get("role") not in {"user", "assistant"}:
            excluded.append({"turn_id": turn_id, "reason": "unsupported_role"})
        else:
            eligible.append(turn)

    query_terms = _terms(query)
    ranked: list[tuple[float, dict[str, Any]]] = []
    scores = _bm25_scores([turn.get("content", "") for turn in eligible], query_terms)
    for turn, score in zip(eligible, scores):
        if not query_terms or score <= 0:
            excluded.append({"turn_id": turn.get("turn_id"), "reason": "no_query_match"})
        else:
            ranked.append((score, turn))
    ranked.sort(key=lambda pair: (
        pair[0], pair[1].get("narrative_order", 0), pair[1].get("turn_id", ""),
    ), reverse=True)

    selected: list[dict[str, Any]] = []
    used_characters = 0
    for score, turn in ranked:
        content = turn.get("content", "")
        excerpt = content if len(content) <= excerpt_limit else content[:excerpt_limit]
        too_many = len(selected) >= max_items
        too_long = used_characters + len(excerpt) > character_budget
        if too_many or too_long:
            excluded.append({
                "turn_id": turn.get("turn_id"),
                "reason": "context_budget" if too_long else "lower_relevance",
                "selection_score": round(score, 3),
            })
            continue
        selected.append({
            "turn_id": turn["turn_id"],
            "role": turn["role"],
            "narrative_order": turn["narrative_order"],
            "content": excerpt,
            "selection_score": round(score, 3),
        })
        used_characters += len(excerpt)
    return {
        "episodes": sorted(selected, key=lambda item: item["narrative_order"]),
        "excluded_episodes": excluded[:100],
        "excluded_episode_count": len(excluded),
    }

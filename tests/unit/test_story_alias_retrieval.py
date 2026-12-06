"""Alias-aware retrieval without relaxing story memory permissions."""

import unittest

from lke.retrieval.story_memory import (
    expand_story_retrieval_query_with_npc_names,
    select_story_episodes,
    select_story_memories,
    visible_story_npc_context,
)


class StoryAliasRetrievalTests(unittest.TestCase):
    def test_unique_names_and_aliases_expand_both_directions_but_ambiguous_aliases_do_not(self):
        npcs = [
            {"entity_id": "mira", "name": "Mira", "aliases": ["Moon Keeper", "the herbalist"]},
            {"entity_id": "sana", "name": "Sana", "aliases": ["the herbalist"]},
        ]

        from_alias = expand_story_retrieval_query_with_npc_names(
            "Ask the moon keeper about the tide.", npcs,
        )
        self.assertIn("Mira", from_alias)
        self.assertNotIn("the herbalist", from_alias)

        from_name = expand_story_retrieval_query_with_npc_names("Mira checked the lock.", npcs)
        self.assertIn("Moon Keeper", from_name)
        self.assertNotIn("the herbalist", from_name)

        ambiguous = "Ask the herbalist about the tide."
        self.assertEqual(expand_story_retrieval_query_with_npc_names(ambiguous, npcs), ambiguous)
        unrelated = "The bell rings at dusk."
        self.assertEqual(expand_story_retrieval_query_with_npc_names(unrelated, npcs), unrelated)

    def test_only_accepted_npcs_visible_at_the_requested_revision_expand_the_query(self):
        branch_npcs = [
            {"npc_entity_id": "liora", "label": "Liora", "aliases": ["Moon Keeper"],
             "public_profile": {}, "review_status": "accepted", "created_revision": 2, "updated_revision": 3},
            {"npc_entity_id": "borin", "label": "Borin", "aliases": ["Shadow Scribe"],
             "public_profile": {}, "review_status": "proposed", "created_revision": 2, "updated_revision": 3},
            {"npc_entity_id": "orin", "label": "Orin", "aliases": ["Star Reader"],
             "public_profile": {}, "review_status": "accepted", "created_revision": 6, "updated_revision": 6},
            {"npc_entity_id": "sana", "label": "Sana", "aliases": ["River Guide"],
             "public_profile": {}, "review_status": "accepted", "created_revision": 2, "updated_revision": 7},
        ]

        visible_npcs = visible_story_npc_context(branch_npcs, as_of_revision=5)
        self.assertEqual([npc["entity_id"] for npc in visible_npcs], ["liora"])
        self.assertEqual(
            expand_story_retrieval_query_with_npc_names("Ask the moon keeper.", visible_npcs),
            "Ask the moon keeper. Liora Moon Keeper",
        )
        self.assertEqual(
            expand_story_retrieval_query_with_npc_names("Ask the shadow scribe.", visible_npcs),
            "Ask the shadow scribe.",
        )

    def test_aliases_recall_memory_and_older_episodes_in_english_and_persian(self):
        english_query = expand_story_retrieval_query_with_npc_names(
            "What did the moon keeper decide?",
            [{"entity_id": "liora", "name": "Liora", "aliases": ["Moon Keeper"]}],
        )
        english_memory = {
            "memory_id": "liora-promise", "version": 1, "kind": "event",
            "content": "Liora promised to return before dawn.", "context_enabled": True,
            "review_status": "accepted", "source_turn_id": None, "narrative_order": 1,
            "created_revision": 1, "importance": 3, "knowledge_scope": "shared", "known_by": [],
        }
        memories = select_story_memories(
            [english_memory], actor_entity_id="hero", as_of_narrative_order=2,
            query=english_query,
        )
        self.assertEqual([item["memory_id"] for item in memories["memories"]], ["liora-promise"])
        episodes = select_story_episodes(
            [{"turn_id": "liora-turn", "role": "assistant", "narrative_order": 1,
              "status": "active", "content": "Liora promised to return before dawn."}],
            as_of_narrative_order=2, query=english_query, recent_character_budget=0,
        )
        self.assertEqual([item["turn_id"] for item in episodes["episodes"]], ["liora-turn"])

        persian_query = expand_story_retrieval_query_with_npc_names(
            "گیاه درمانگر بعد از ظهر چه کرد؟",
            [{"entity_id": "mina", "name": "مینا", "aliases": ["گیاه‌درمانگر"]}],
        )
        self.assertIn("مینا", persian_query)
        persian_memory = {**english_memory, "memory_id": "mina-event", "content": "مینا صدای زنگ را شنید."}
        memories = select_story_memories(
            [persian_memory], actor_entity_id="hero", as_of_narrative_order=2,
            query=persian_query,
        )
        self.assertEqual([item["memory_id"] for item in memories["memories"]], ["mina-event"])


if __name__ == "__main__":
    unittest.main()

"""Tree query translation plugin based on CQP/Tree 
(https://github.com/Niklas-Deworetzki/cqp-tree).

Enable with PLUGINS=["plugins.korp_cqp_tree"].
"""

import re
from collections.abc import Mapping
from typing import Any
from pathlib import Path
import anyio

from cqp_tree import translate as tree_translate
from cqp_tree import default_configuration, known_translators

from korp.dependencies import Ctx

class TreeQueryTranslator:
    """Tree query translator supporting Grew, dep_search, deptreepy and more.
    """

    languages =  frozenset(known_translators.keys())
    cqptree_config = default_configuration()

    def _tree_translate_sync(self, language: str, query: str) -> str:
        self.cqptree_config.translator = language
        try: 
            translation = tree_translate(
                query, 
                self.cqptree_config, 
                prohibit_recipes=True)
        except Exception as error:
            raise ValueError("{}".format(error))
        return translation

    async def translate(self, ctx: Ctx, language: str, query: str) -> str:
        """Translate a tree query in one of the languages supported by CQP/Tree
        into a CQL expression.

        Returns:
            One CQL expression.

        Raises:
            ValueError: If the input cannot be parsed.
        """
        return await anyio.to_thread.run_sync(
            self._tree_translate_sync, language, query)


def create_translator(config: Mapping[str, Any]) -> TreeQueryTranslator:
    """Create a query translator provider for this plugin.

    Korp calls this factory at app creation with this plugin's `PLUGINS_CONFIG`
    entry (or an empty mapping).
    Validate settings and initialize reusable library configuration here.

    Returns:
        The configured provider.
    """
    return TreeQueryTranslator()


QUERY_TRANSLATOR_FACTORY = create_translator


"""python3 scripts/test_cookbook.py: the parser reads every recipe, odd spellings included."""
import json
import pathlib
import re
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cookbook  # noqa: E402

FOLDER = HERE.parent / "projects/recipes"


class Cookbook(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (FOLDER / "recipes.md").read_text(encoding="utf-8")
        cls.recipes = {r["slug"]: r for r in cookbook.parse(cls.source)}
        cls.out = pathlib.Path(tempfile.mkdtemp()) / "site"
        cookbook.main([str(FOLDER), str(cls.out)])

    def test_nothing_is_lost(self):
        self.assertEqual(len(self.recipes), len(re.findall(r"(?m)^## ", self.source)))
        self.assertEqual(sum(len(i) for r in self.recipes.values() for _, i in r["groups"]), len(re.findall(r"(?m)^- ", self.source)))
        self.assertEqual(sum(len(r["steps"]) for r in self.recipes.values()), len(re.findall(r"(?m)^[0-9]+[.] ", self.source)))

    def test_headings_without_bold_and_grouped_ingredients(self):
        self.assertEqual(len(self.recipes["dutch-baby"]["steps"]), 4)
        self.assertEqual(len(self.recipes["chocolate-chip-cookies"]["groups"][0][1]), 9)
        self.assertEqual(len(self.recipes["fish-with-pecan-butter-sauce-and-meuniere-sauce"]["groups"]), 3)

    def test_pages(self):
        for slug in self.recipes:
            page = (self.out / slug / "index.html").read_text(encoding="utf-8")
            graph = json.loads(re.search(r'ld\+json">(.*?)</script>', page, re.S).group(1))["@graph"]
            recipe = next(x for x in graph if x["@type"] == "Recipe")
            self.assertTrue(recipe["recipeIngredient"] and recipe["recipeInstructions"], slug)
            self.assertLessEqual(len(re.search(r'name="description" content="([^"]*)"', page).group(1)), 175, slug)

    def test_reworded_notes_still_match_a_recipe(self):
        notes = json.loads((FOLDER / "site.json").read_text(encoding="utf-8"))["cookbook"]["notes"]
        self.assertLessEqual(set(notes), set(self.recipes))

    def test_a_broken_file_is_refused(self):
        with self.assertRaises(SystemExit):
            cookbook.parse("# Mains\n\n## Stew\n\n**Ingredients**\n\n- beef\n")


if __name__ == "__main__":
    unittest.main()

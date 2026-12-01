# -*- coding: utf-8 -*-

from collective.iconifiedcategory.tests.base import BaseTestCase
from collective.iconifiedcategory.upgrades import upgrade_to_2108
from Products.CMFPlone.utils import base_hasattr


class TestUpgrades(BaseTestCase):

    def test_upgrade_to_2108(self):
        """only_pdf is replaced by accepted_formats."""
        category = self.portal.config['group-1']['category-1-1']
        subcategory = category['subcategory-1-1-1']
        other_category = self.portal.config['group-1']['category-1-2']
        category.only_pdf = True
        subcategory.only_pdf = True
        other_category.only_pdf = False
        upgrade_to_2108(self.portal)
        self.assertEqual(category.accepted_formats, ['pdf'])
        self.assertEqual(subcategory.accepted_formats, ['pdf'])
        self.assertEqual(other_category.accepted_formats, [])
        for obj in (category, subcategory, other_category):
            self.assertFalse(base_hasattr(obj, 'only_pdf'))

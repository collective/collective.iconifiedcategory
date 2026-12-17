# -*- coding: utf-8 -*-

from collective.iconifiedcategory.testing import (
    COLLECTIVE_ICONIFIED_CATEGORY_INTEGRATION_TESTING,
)
from plone.base.interfaces import INonInstallable
from zope.component import getAllUtilitiesRegisteredFor

import unittest


class TestHiddenProfiles(unittest.TestCase):

    layer = COLLECTIVE_ICONIFIED_CATEGORY_INTEGRATION_TESTING

    def test_getNonInstallableProfiles(self):
        hidden = []
        for util in getAllUtilitiesRegisteredFor(INonInstallable):
            hidden.extend(getattr(util, "getNonInstallableProfiles", list)())
        self.assertIn("collective.iconifiedcategory:uninstall", hidden)
        self.assertNotIn("collective.iconifiedcategory:default", hidden)

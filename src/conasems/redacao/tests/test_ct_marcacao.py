# -*- coding: utf-8 -*-
from conasems.redacao.content.marcacao import IMarcacao  # NOQA E501
from conasems.redacao.testing import CONASEMS_REDACAO_INTEGRATION_TESTING  # noqa
from plone import api
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.dexterity.interfaces import IDexterityFTI
from zope.component import createObject
from zope.component import queryUtility

import unittest


class MarcacaoIntegrationTest(unittest.TestCase):

    layer = CONASEMS_REDACAO_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.parent = self.portal

    def test_ct_marcacao_schema(self):
        fti = queryUtility(IDexterityFTI, name="Marcacao")
        schema = fti.lookupSchema()
        self.assertEqual(IMarcacao, schema)

    def test_ct_marcacao_fti(self):
        fti = queryUtility(IDexterityFTI, name="Marcacao")
        self.assertTrue(fti)

    def test_ct_marcacao_factory(self):
        fti = queryUtility(IDexterityFTI, name="Marcacao")
        factory = fti.factory
        obj = createObject(factory)

        self.assertTrue(
            IMarcacao.providedBy(obj),
            "IMarcacao not provided by {0}!".format(
                obj,
            ),
        )

    def test_ct_marcacao_adding(self):
        setRoles(self.portal, TEST_USER_ID, ["Contributor"])
        obj = api.content.create(
            container=self.portal,
            type="Marcacao",
            id="marcacao",
        )

        self.assertTrue(
            IMarcacao.providedBy(obj),
            "IMarcacao not provided by {0}!".format(
                obj.id,
            ),
        )

        parent = obj.__parent__
        self.assertIn("marcacao", parent.objectIds())

        # check that deleting the object works too
        api.content.delete(obj=obj)
        self.assertNotIn("marcacao", parent.objectIds())

    def test_ct_marcacao_globally_addable(self):
        setRoles(self.portal, TEST_USER_ID, ["Contributor"])
        fti = queryUtility(IDexterityFTI, name="Marcacao")
        self.assertTrue(fti.global_allow, "{0} is not globally addable!".format(fti.id))

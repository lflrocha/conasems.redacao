# -*- coding: utf-8 -*-
from conasems.redacao.content.pauta import IPauta  # NOQA E501
from conasems.redacao.testing import CONASEMS_REDACAO_INTEGRATION_TESTING  # noqa
from plone import api
from plone.api.exc import InvalidParameterError
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.dexterity.interfaces import IDexterityFTI
from zope.component import createObject
from zope.component import queryUtility

import unittest


class PautaIntegrationTest(unittest.TestCase):

    layer = CONASEMS_REDACAO_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.parent = self.portal

    def test_ct_pauta_schema(self):
        fti = queryUtility(IDexterityFTI, name="Pauta")
        schema = fti.lookupSchema()
        self.assertEqual(IPauta, schema)

    def test_ct_pauta_fti(self):
        fti = queryUtility(IDexterityFTI, name="Pauta")
        self.assertTrue(fti)

    def test_ct_pauta_factory(self):
        fti = queryUtility(IDexterityFTI, name="Pauta")
        factory = fti.factory
        obj = createObject(factory)

        self.assertTrue(
            IPauta.providedBy(obj),
            "IPauta not provided by {0}!".format(
                obj,
            ),
        )

    def test_ct_pauta_adding(self):
        setRoles(self.portal, TEST_USER_ID, ["Contributor"])
        obj = api.content.create(
            container=self.portal,
            type="Pauta",
            id="pauta",
        )

        self.assertTrue(
            IPauta.providedBy(obj),
            "IPauta not provided by {0}!".format(
                obj.id,
            ),
        )

        parent = obj.__parent__
        self.assertIn("pauta", parent.objectIds())

        # check that deleting the object works too
        api.content.delete(obj=obj)
        self.assertNotIn("pauta", parent.objectIds())

    def test_ct_pauta_globally_addable(self):
        setRoles(self.portal, TEST_USER_ID, ["Contributor"])
        fti = queryUtility(IDexterityFTI, name="Pauta")
        self.assertTrue(fti.global_allow, "{0} is not globally addable!".format(fti.id))

    def test_ct_pauta_filter_content_type_true(self):
        setRoles(self.portal, TEST_USER_ID, ["Contributor"])
        fti = queryUtility(IDexterityFTI, name="Pauta")
        portal_types = self.portal.portal_types
        parent_id = portal_types.constructContent(
            fti.id,
            self.portal,
            "pauta_id",
            title="Pauta container",
        )
        self.parent = self.portal[parent_id]
        with self.assertRaises(InvalidParameterError):
            api.content.create(
                container=self.parent,
                type="Document",
                title="My Content",
            )

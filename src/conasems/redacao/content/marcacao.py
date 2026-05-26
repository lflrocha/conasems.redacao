# -*- coding: utf-8 -*-

from plone.autoform.interfaces import IFormFieldProvider
from plone.supermodel import model
from zope import schema
from zope.interface import implementer
from zope.interface import provider
from plone.dexterity.content import Item
from plone.app.z3cform.widget import DatetimeFieldWidget
from plone.autoform import directives
from zope.schema.interfaces import IContextAwareDefaultFactory

from Acquisition import aq_parent
# from conasems.redacao import _

@provider(IContextAwareDefaultFactory)
def default_data(context):
    parent = context

    if getattr(parent, "portal_type", None) != "Pauta":
        parent = aq_parent(context)

    return getattr(parent, "data", None)


@provider(IContextAwareDefaultFactory)
def default_reporter(context):
    parent = context

    if getattr(parent, "portal_type", None) != "Pauta":
        parent = aq_parent(context)

    return getattr(parent, "reporter", u"")


@provider(IFormFieldProvider)
class IMarcacao(model.Schema):
    """Marker interface and Dexterity Python Schema for Marcacao"""

    title = schema.TextLine(
        title=u"Entrevistado",
        required=True,
    )

    credito = schema.TextLine(
        title=u"Crédito do entrevistado",
        required=False,
    )

    data = schema.Datetime(
        title=u"Data e hora",
        required=False,
        defaultFactory=default_data,
    )

    reporter = schema.TextLine(
        title=u"Repórter",
        required=False,
        defaultFactory=default_reporter,
    )
    local = schema.TextLine(
        title=u"Local",
        required=False,
    )

    observacoes = schema.Text(
        title=u"Observações",
        required=False,
    )


@implementer(IMarcacao)
class Marcacao(Item):
    """Content-type class for IMarcacao"""

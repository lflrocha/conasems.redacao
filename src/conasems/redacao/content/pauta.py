# -*- coding: utf-8 -*-
from plone.dexterity.content import Container
from zope.interface import implementer

from plone.autoform import directives
from plone.supermodel import model
from z3c.form.browser.orderedselect import OrderedSelectFieldWidget
from zope import schema

from z3c.form.browser.select import SelectFieldWidget

from zope.schema.vocabulary import SimpleVocabulary

from plone.app.textfield import RichText
from plone.app.textfield.value import RichTextValue

class IPauta(model.Schema):
    """Pauta jornalística."""

    title = schema.TextLine(
        title=u"Título da pauta",
        required=True,
    )

    data = schema.Datetime(
        title=u"Data e hora",
        required=True,
    )

    directives.widget("produtor", SelectFieldWidget)
    produtor = schema.Choice(
        title=u"Produtor",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("reporter", SelectFieldWidget)
    reporter = schema.Choice(
        title=u"Repórter",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    tipo = schema.Choice(
        title=u"Tipo",
        description=u"Tipo da matéria ou formato de produção.",
        vocabulary="conasems.redacao.tipos_pauta",
        required=True,
    )

    local = schema.TextLine(
        title=u"Local",
        required=True,
    )

    pauta = RichText(
        title=u"Pauta",
        required=True,
    )

    enfoque = RichText(
        title=u"Enfoque",
        required=False,
    )

    contexto = RichText(
        title=u"Contexto",
        required=False,
    )
    
    observacoes = RichText(
        title=u"Observações",
        required=False,
    )

    cartoes = RichText(
        title=u"Cartões",
        required=False,
    )



@implementer(IPauta)
class Pauta(Container):
    """Content-type class for IPauta"""

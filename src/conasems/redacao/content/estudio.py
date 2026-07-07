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

class IEstudio(model.Schema):
    """Marcação no estúdio."""

    title = schema.TextLine(
        title=u"Título da pauta",
        required=True,
    )

    inicio = schema.Datetime(
        title=u"Data e hora de início",
        required=True,
    )

    fim = schema.Datetime(
        title=u"Data e hora de fim",
        required=True,
    )

    directives.widget("produtor", SelectFieldWidget)
    produtor = schema.Choice(
        title=u"Produtor",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("apresentador", SelectFieldWidget)
    apresentador = schema.Choice(
        title=u"Apresentador",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("diretor", SelectFieldWidget)
    diretor = schema.Choice(
        title=u"Diretor",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    descricao = RichText(
        title=u"Descrição da pauta",
        required=False,
    )

    observacao = RichText(
        title=u"Observação",
        required=False,
    )


@implementer(IEstudio)
class Estudio(Container):
    """Marcação no estúdio."""

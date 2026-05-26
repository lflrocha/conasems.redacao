# -*- coding: utf-8 -*-

from plone.app.textfield import RichText
from plone.autoform import directives
from plone.dexterity.content import Container
from plone.supermodel import model
from z3c.form.browser.select import SelectFieldWidget
from zope import schema
from zope.interface import implementer

from plone.autoform import directives
from z3c.form.browser.orderedselect import OrderedSelectFieldWidget


from zope.schema.vocabulary import SimpleVocabulary


class IProduto(model.Schema):
    """Produto derivado de uma pauta."""

    title = schema.TextLine(
        title=u"Produto",
        required=True,
    )

    directives.widget("canais_veiculacao", OrderedSelectFieldWidget)
    canais_veiculacao = schema.List(
        title=u"Canais de veiculação",
        description=u"Programas, mídias ou produtos em que a pauta será veiculada.",
        value_type=schema.Choice(
            vocabulary="conasems.redacao.canais_veiculacao"
        ),
        required=True,
    )

    responsavel = schema.TextLine(
        title=u"Responsável",
        required=False,
    )

    prazo = schema.Datetime(
        title=u"Prazo",
        required=False,
    )

    directives.widget("editor_texto", SelectFieldWidget)
    editor_texto = schema.Choice(
        title=u"Editor de texto",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("editor_imagem", SelectFieldWidget)
    editor_imagem = schema.Choice(
        title=u"Editor de imagem",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("revisor", SelectFieldWidget)
    revisor = schema.Choice(
        title=u"Revisor",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("aprovacao", SelectFieldWidget)
    aprovacao = schema.Choice(
        title=u"Aprovação",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )

    directives.widget("publicador", SelectFieldWidget)
    publicador = schema.Choice(
        title=u"Publicador",
        vocabulary="plone.app.vocabularies.Users",
        required=False,
    )


    roteiro = RichText(
        title=u"Roteiro / texto do repórter",
        required=False,
    )

    observacoes = schema.Text(
        title=u"Observações",
        required=False,
    )


@implementer(IProduto)
class Produto(Container):
    """Produto."""

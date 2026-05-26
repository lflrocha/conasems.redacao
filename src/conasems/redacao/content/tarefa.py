# -*- coding: utf-8 -*-

from plone.dexterity.content import Item
from plone.supermodel import model
from zope import schema
from zope.interface import implementer


class ITarefa(model.Schema):
    """Tarefa relacionada a um produto."""

    title = schema.TextLine(
        title=u"Título",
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

    observacao = schema.Text(
        title=u"Observação",
        required=False,
    )

    concluida = schema.Bool(
        title=u"Concluída",
        required=False,
        default=False,
    )


@implementer(ITarefa)
class Tarefa(Item):
    """Tarefa."""

# -*- coding: utf-8 -*-

from Acquisition import aq_parent
from plone.dexterity.browser.add import DefaultAddForm
from plone.dexterity.browser.add import DefaultAddView
from plone.dexterity.browser.edit import DefaultEditForm


def parent_url(context):
    parent = aq_parent(context)

    if parent is not None:
        return parent.absolute_url()

    return context.absolute_url()


class MarcacaoAddForm(DefaultAddForm):
    """Add form da Marcação."""

    def nextURL(self):
        return self.context.absolute_url()


class MarcacaoAddView(DefaultAddView):
    form = MarcacaoAddForm


class MarcacaoEditForm(DefaultEditForm):
    """Edit form da Marcação."""

    def nextURL(self):
        return parent_url(self.context)

# -*- coding: utf-8 -*-

from Acquisition import aq_parent


def preenche_marcacao(obj, event):
    parent = aq_parent(obj)

    if getattr(parent, "portal_type", None) != "Pauta":
        return

    if not getattr(obj, "data", None):
        obj.data = getattr(parent, "data", None)

    if not getattr(obj, "reporter", None):
        obj.reporter = getattr(parent, "reporter", u"")

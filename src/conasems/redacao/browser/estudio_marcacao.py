# -*- coding: utf-8 -*-

from Products.Five import BrowserView
from Products.CMFCore.utils import getToolByName
from plone import api


class EstudioMarcacaoView(BrowserView):
    """View de uma marcação no estúdio."""

    def workflow_state(self):
        workflow = getToolByName(self.context, "portal_workflow")
        return workflow.getInfoFor(self.context, "review_state", "")

    def workflow_title(self):
        state = self.workflow_state()
        estados = {
            "private": "Privado",
            "published": "Publicado",
            "planejado": "Planejado",
            "agendado": "Agendado",
            "realizado": "Realizado",
        }
        return estados.get(state, state)

    def formata_data_hora(self, data):
        if not data:
            return ""

        try:
            return data.strftime("%d/%m/%Y às %H:%M")
        except Exception:
            return data.strftime("%d/%m/%Y às %H:%M")

    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)
        if not user:
            return userid

        return user.getProperty("fullname") or userid

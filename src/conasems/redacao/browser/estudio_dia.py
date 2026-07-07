# -*- coding: utf-8 -*-

from datetime import datetime

from DateTime import DateTime
from Products.Five import BrowserView
from Products.CMFCore.utils import getToolByName
from plone import api


class EstudioDiaView(BrowserView):
    """Lista as marcações de estúdio de um dia."""

    def data_param(self):
        data = self.request.form.get("data")

        if data:
            return data

        return datetime.now().strftime("%Y-%m-%d")

    def inicio_dia(self):
        data = self.data_param()
        return DateTime("{} 00:00:00 GMT-3".format(data))


    def fim_dia(self):
        data = self.data_param()
        return DateTime("{} 23:59:59 GMT-3".format(data))

    def marcacoes(self):
        catalog = getToolByName(self.context, "portal_catalog")

        brains = catalog(
            portal_type="Estudio",
            inicio={
                "query": (self.inicio_dia(), self.fim_dia()),
                "range": "min:max",
            },
            sort_on="inicio",
        )

        return [brain.getObject() for brain in brains]

    def workflow_state(self, obj):
        workflow = getToolByName(self.context, "portal_workflow")
        return workflow.getInfoFor(obj, "review_state", "")

    def workflow_title(self, obj):
        estados = {
            "private": "Privado",
            "published": "Publicado",
            "planejado": "Planejado",
            "agendado": "Agendado",
            "realizado": "Realizado",
        }

        return estados.get(self.workflow_state(obj), self.workflow_state(obj))

    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)
        if not user:
            return userid

        return user.getProperty("fullname") or userid


    def formata_hora(self, data):
        if not data:
            return ""

        return DateTime(data).toZone("Brazil/East").strftime("%H:%M")


    def formata_data(self, data):
        if not data:
            return ""

        return DateTime(data).toZone("Brazil/East").strftime("%d/%m/%Y")

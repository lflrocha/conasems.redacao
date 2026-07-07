# -*- coding: utf-8 -*-

from DateTime import DateTime
from Products.Five import BrowserView
from Products.CMFCore.utils import getToolByName

import json


class EstudioJsonView(BrowserView):
    """Retorna as marcações do estúdio em JSON para o FullCalendar."""

    def event_color(self, obj):
        workflow = getToolByName(self.context, "portal_workflow")
        state = workflow.getInfoFor(obj, "review_state", "")

        colors = {
            "planejado": "#6b7280",
            "agendado": "#16a34a",
            "realizado": "#1f2937",
        }

        return colors.get(state, "#2563eb")

    def __call__(self):
        self.request.response.setHeader(
            "Content-Type", "application/json"
        )

        catalog = getToolByName(self.context, "portal_catalog")

        resultados = catalog(
            portal_type="Estudio",
            sort_on="inicio",
        )

        eventos = []

        for brain in resultados:
            obj = brain.getObject()

            inicio = obj.inicio
            fim = obj.fim

            if isinstance(inicio, DateTime):
                inicio = inicio.asdatetime()

            if isinstance(fim, DateTime):
                fim = fim.asdatetime()


            cor = self.event_color(obj)

            eventos.append({
                "id": brain.UID,
                "title": brain.Title,
                "start": inicio.isoformat(),
                "end": fim.isoformat(),
                "url": brain.getURL(),
                "backgroundColor": cor,
                "borderColor": cor,
                "textColor": "#ffffff",
            })

        return json.dumps(eventos)

# -*- coding: utf-8 -*-

import json

from Products.Five import BrowserView
from plone import api


class PautasJsonView(BrowserView):
    """JSON para FullCalendar."""

    PAUTA_COLOR = "#2563eb"
    MARCACAO_COLOR = "#059669"

    def serialize_pauta(self, obj):
        data = getattr(obj, "data", None)

        if not data:
            return None

        reporter = getattr(obj, "reporter", "")
        tipo = getattr(obj, "tipo", "")


        hora = data.strftime('%H:%M')
        titulo = obj.Title()

        if titulo:
            titulo = u"{}".format(titulo)

        return {
            "id": obj.UID(),
            "title": titulo,
            "start": data.isoformat(),
            "url": obj.absolute_url(),
            "backgroundColor": self.PAUTA_COLOR,
            "borderColor": self.PAUTA_COLOR,
            "extendedProps": {
                "tipo": tipo,
                "reporter": reporter,
                "produtor": getattr(obj, "produtor", ""),
                "content_type": "pauta",
            },
        }

    def serialize_marcacao(self, obj):
        data = getattr(obj, "data", None)

        if not data:
            return None

        pauta = obj.aq_parent

        titulo = u"📍 {}".format(obj.Title())

        return {
            "id": obj.UID(),
            "title": titulo,
            "start": data.isoformat(),
            "url": obj.absolute_url(),
            "backgroundColor": self.MARCACAO_COLOR,
            "borderColor": self.MARCACAO_COLOR,
            "extendedProps": {
                "content_type": "marcacao",
                "pauta": pauta.Title(),
            },
        }

    def __call__(self):

        catalog = api.portal.get_tool("portal_catalog")

        eventos = []

        # PAUTAS
        pautas = catalog(
            portal_type="Pauta",
            sort_on="data",
            sort_order="ascending",
        )

        for brain in pautas:
            obj = brain.getObject()

            evento = self.serialize_pauta(obj)

            if evento:
                eventos.append(evento)

        # MARCACOES
        # marcacoes = catalog(
        #     portal_type="Marcacao",
        #     sort_on="data",
        #     sort_order="ascending",
        # )
        #
        # for brain in marcacoes:
        #     obj = brain.getObject()
        #
        #     evento = self.serialize_marcacao(obj)
        #
        #     if evento:
        #         eventos.append(evento)

        self.request.response.setHeader(
            "Content-Type",
            "application/json"
        )

        return json.dumps(eventos)

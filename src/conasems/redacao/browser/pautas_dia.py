# -*- coding: utf-8 -*-

from DateTime import DateTime
from Products.Five.browser import BrowserView
from plone import api

class PautasDiaView(BrowserView):
    """Lista pautas de um dia."""

    def data_param(self):
        return self.request.form.get("data")

    def data_base(self):
        data = self.data_param()

        if data:
            ano, mes, dia = data.split("-")
            return DateTime(int(ano), int(mes), int(dia))

        return DateTime()

    def hora_ordem(self, obj):
        obj_data = getattr(obj, "data", None)

        if not obj_data:
            return ""

        if hasattr(obj_data, "strftime"):
            return obj_data.strftime("%H:%M")

        return "%02d:%02d" % (obj_data.hour(), obj_data.minute())

    def workflow_state(self, obj):
        wftool = self.context.portal_workflow
        return wftool.getInfoFor(obj, "review_state", "")

    def workflow_title(self, obj):
        estado = self.workflow_state(obj)

        titulos = {
            "sugestao": u"Sugestão",
            "em_pauta": u"Em pauta",
            "arquivada": u"Arquivada",
        }

        return titulos.get(estado, estado)


    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)
        if not user:
            return userid

        return user.getProperty("fullname") or userid


    def pautas(self):
        catalog = self.context.portal_catalog

        data = self.data_base()

        brains = catalog(
            portal_type="Pauta",
            sort_on="sortable_title",
        )

        resultado = []

        for brain in brains:
            obj = brain.getObject()
            obj_data = getattr(obj, "data", None)

            if not obj_data:
                continue

            # Python datetime/date
            if hasattr(obj_data, "year") and not callable(obj_data.year):
                ano = obj_data.year
                mes = obj_data.month
                dia = obj_data.day

            # Zope DateTime
            else:
                ano = obj_data.year()
                mes = obj_data.month()
                dia = obj_data.day()

            if (
                ano == data.year()
                and mes == data.month()
                and dia == data.day()
            ):
                resultado.append(obj)

        resultado.sort(key=self.hora_ordem)

        return resultado

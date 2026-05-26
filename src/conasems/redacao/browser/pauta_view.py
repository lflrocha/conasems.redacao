# -*- coding: utf-8 -*-

from Products.Five.browser import BrowserView
from plone import api


class PautaView(BrowserView):
    """Visualização customizada da pauta."""

    def canais(self):
        return getattr(self.context, "canais_veiculacao", []) or []

    def marcacoes(self):
        itens = []

        for obj_id, obj in self.context.objectItems():
            if getattr(obj, "portal_type", None) == "Marcacao":
                itens.append(obj)

        itens.sort(key=lambda obj: getattr(obj, "data", None))

        return itens

    def formata_data_hora(self, obj):
        obj_data = getattr(obj, "data", None)

        if not obj_data:
            return ""

        if hasattr(obj_data, "strftime"):
            return obj_data.strftime("%d/%m/%Y %H:%M")

        return "%02d/%02d/%04d %02d:%02d" % (
            obj_data.day(),
            obj_data.month(),
            obj_data.year(),
            obj_data.hour(),
            obj_data.minute(),
        )

    def formata_prazo(self, obj):
        obj_data = getattr(obj, "prazo", None)

        if not obj_data:
            return ""

        if hasattr(obj_data, "strftime"):
            return obj_data.strftime("%d/%m/%Y %H:%M")

        return "%02d/%02d/%04d %02d:%02d" % (
            obj_data.day(),
            obj_data.month(),
            obj_data.year(),
            obj_data.hour(),
            obj_data.minute(),
        )



    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)
        if not user:
            return userid

        return user.getProperty("fullname") or userid

    def produtos(self):
        produtos = [
            obj for obj in self.context.objectValues()
            if obj.portal_type == "Produto"
        ]

        produtos.sort(key=lambda obj: getattr(obj, "tipo_produto", "") or "")
        return produtos

    def workflow_state(self):
        wftool = self.context.portal_workflow
        return wftool.getInfoFor(self.context, "review_state", "")

    def workflow_title(self):
        estado = self.workflow_state()

        titulos = {
            "sugestao": u"Sugestão",
            "em_pauta": u"Em pauta",
            "arquivada": u"Arquivada",
        }

        return titulos.get(estado, estado)

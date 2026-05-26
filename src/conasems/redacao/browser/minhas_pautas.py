# -*- coding: utf-8 -*-

from Products.Five import BrowserView
from plone import api


class MinhasPautasView(BrowserView):
    """Lista pautas em pauta relacionadas ao usuário logado."""

    campos_usuario = (
        "reporter",
        "produtor",
        "responsavel",
        "responsaveis",
    )

    def usuario_atual(self):
        user = api.user.get_current()
        return user.getId() if user else ""

    def _valor_tem_usuario(self, valor, userid):
        if not valor or not userid:
            return False

        if isinstance(valor, (list, tuple, set)):
            return userid in valor

        return valor == userid

    def usuario_no_objeto(self, obj, userid):
        for campo in self.campos_usuario:
            if self._valor_tem_usuario(getattr(obj, campo, None), userid):
                return True

        return False

    def usuario_em_filhos(self, pauta, userid):
        for item in pauta.objectValues():
            if self.usuario_no_objeto(item, userid):
                return True

        return False

    def pautas(self):
        userid = self.usuario_atual()
        if not userid:
            return []

        catalog = api.portal.get_tool("portal_catalog")

        brains = catalog(
            portal_type="Pauta",
            review_state="em_pauta",
            sort_on="modified",
            sort_order="reverse",
        )

        pautas = []

        for brain in brains:
            pauta = brain.getObject()

            if self.usuario_no_objeto(pauta, userid):
                pautas.append(pauta)
                continue

            if self.usuario_em_filhos(pauta, userid):
                pautas.append(pauta)

        return pautas

    def format_datetime_br(self, value):
        if not value:
            return ""

        if hasattr(value, "asdatetime"):
            value = value.asdatetime()

        return value.strftime("%d/%m/%Y %H:%M")

    def format_date_br(self, value):
        if not value:
            return ""

        if hasattr(value, "asdatetime"):
            value = value.asdatetime()

        return value.strftime("%d/%m/%Y")

    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)
        if not user:
            return userid

        return user.getProperty("fullname") or userid

    def workflow_state(self, obj):
        wftool = api.portal.get_tool("portal_workflow")
        return wftool.getInfoFor(obj, "review_state", "")

    def workflow_title(self, obj):
        estado = self.workflow_state(obj)

        titulos = {
            "sugestao": u"Sugestão",
            "em_pauta": u"Em pauta",
            "arquivada": u"Arquivada",
            "planejado": u"Planejado",
            "agendado": u"Agendado",
            "realizado": u"Realizado",
        }

        return titulos.get(estado, estado)

    def minha_funcao(self, pauta):
        userid = self.usuario_atual()
        funcoes = []

        if self._valor_tem_usuario(getattr(pauta, "produtor", None), userid):
            funcoes.append(u"Produtor")

        if self._valor_tem_usuario(getattr(pauta, "reporter", None), userid):
            funcoes.append(u"Repórter")

        for item in pauta.objectValues():
            if self._valor_tem_usuario(getattr(item, "reporter", None), userid):
                funcoes.append(u"Marcação")

            if (
                self._valor_tem_usuario(getattr(item, "produtor", None), userid)
                or self._valor_tem_usuario(getattr(item, "responsavel", None), userid)
                or self._valor_tem_usuario(getattr(item, "responsaveis", None), userid)
            ):
                funcoes.append(u"Produto")

        return u" / ".join(sorted(set(funcoes))) or u"Participante"

    def minhas_tarefas(self, pauta):
        userid = self.usuario_atual()
        tarefas = []

        if self._valor_tem_usuario(getattr(pauta, "produtor", None), userid):
            tarefas.append({
                "tipo": u"Pauta",
                "titulo": pauta.Title(),
                "texto": u"Produzir e acompanhar a execução da pauta.",
                "url": pauta.absolute_url(),
            })

        if self._valor_tem_usuario(getattr(pauta, "reporter", None), userid):
            tarefas.append({
                "tipo": u"Pauta",
                "titulo": pauta.Title(),
                "texto": u"Realizar a cobertura jornalística da pauta.",
                "url": pauta.absolute_url(),
            })

        for item in pauta.objectValues():
            titulo = item.Title()
            url = item.absolute_url()

            if self._valor_tem_usuario(getattr(item, "reporter", None), userid):
                tarefas.append({
                    "tipo": u"Marcação",
                    "titulo": titulo,
                    "texto": u"Participar desta marcação.",
                    "url": url,
                })

            if (
                self._valor_tem_usuario(getattr(item, "produtor", None), userid)
                or self._valor_tem_usuario(getattr(item, "responsavel", None), userid)
                or self._valor_tem_usuario(getattr(item, "responsaveis", None), userid)
            ):
                tarefas.append({
                    "tipo": u"Produto",
                    "titulo": titulo,
                    "texto": u"Executar ou acompanhar este produto.",
                    "url": url,
                })

        if not tarefas:
            tarefas.append({
                "tipo": u"Pauta",
                "titulo": pauta.Title(),
                "texto": u"Acompanhar esta pauta.",
                "url": pauta.absolute_url(),
            })

        return tarefas

# -*- coding: utf-8 -*-

from Products.Five import BrowserView
from plone import api


class MinhasPautasView(BrowserView):

    def usuario_atual(self):
        return api.user.get_current().getId()

    def usuario_no_objeto(self, obj, userid):
        campos = [
            'reporter',
            'produtor',
            'responsavel',
            'responsaveis',
        ]

        for campo in campos:
            valor = getattr(obj, campo, None)

            if not valor:
                continue

            if isinstance(valor, (list, tuple, set)):
                if userid in valor:
                    return True
            else:
                if valor == userid:
                    return True

        return False

    def usuario_em_filhos(self, pauta, userid):
        for item in pauta.objectValues():
            if self.usuario_no_objeto(item, userid):
                return True

        return False

    def pautas(self):
        userid = self.usuario_atual()

        catalog = api.portal.get_tool('portal_catalog')

        brains = catalog(
            portal_type='Pauta',
            review_state='em_pauta',
            sort_on='modified',
            sort_order='reverse',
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


    def user_fullname(self, userid):
        if not userid:
            return ""

        user = api.user.get(userid=userid)

        if not user:
            return userid

        return user.getProperty("fullname") or userid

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


    def minha_funcao(self, pauta):
        userid = api.user.get_current().getId()

        funcoes = []

        if getattr(pauta, "produtor", None) == userid:
            funcoes.append("Produtor")

        if getattr(pauta, "reporter", None) == userid:
            funcoes.append("Repórter")

        for item in pauta.objectValues():
            if getattr(item, "reporter", None) == userid:
                funcoes.append("Marcação")

            if getattr(item, "responsavel", None) == userid:
                funcoes.append("Produto")

        return " / ".join(sorted(set(funcoes))) or "Participante"


    def minha_tarefa(self, pauta):
        userid = api.user.get_current().getId()

        tarefas = []

        if getattr(pauta, "produtor", None) == userid:
            tarefas.append("Produzir e acompanhar a execução da pauta.")

        if getattr(pauta, "reporter", None) == userid:
            tarefas.append("Realizar a cobertura jornalística da pauta.")

        for item in pauta.objectValues():
            titulo = item.Title()

            if getattr(item, "reporter", None) == userid:
                tarefas.append(u"Participar da marcação: {}".format(titulo))

            if getattr(item, "responsavel", None) == userid:
                tarefas.append(u"Executar o produto: {}".format(titulo))

        return " ".join(tarefas) or "Acompanhar esta pauta."

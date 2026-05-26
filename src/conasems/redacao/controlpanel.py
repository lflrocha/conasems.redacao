# -*- coding: utf-8 -*-

from plone.app.registry.browser import controlpanel
from plone.autoform import directives
from plone.supermodel import model
from zope import schema


class IRedacaoSettings(model.Schema):

    tipos_pauta = schema.List(
        title=u"Tipos de pauta",
        description=u"Um item por linha.",
        value_type=schema.TextLine(),
        required=False,
        default=[
            u"Stand-up",
            u"Entrevista",
            u"Reportagem",
            u"Nota",
            u"Boletim",
            u"Matéria especial",
            u"Cobertura de evento",
            u"Outro",
        ],
    )

    canais_veiculacao = schema.List(
        title=u"Canais de veiculação",
        description=u"Um item por linha.",
        value_type=schema.TextLine(),
        required=False,
        default=[
            u"Minuto CONASEMS",
            u"CONASEMS em Pauta",
            u"Estação SUS",
            u"Saúde sem Fronteiras",
            u"CIT em Foco",
            u"Webdoc",
            u"YouTube",
            u"Instagram",
            u"Outro",
        ],
    )


    tipos_produto = schema.List(
        title=u"Tipos de produto",
        value_type=schema.TextLine(),
        required=False,
        default=[
            u"Vídeo",
            u"Texto jornalístico",
            u"Card",
            u"Podcast",
            u"Programete",
            u"Programa",
            u"Outro",
        ],
    )


class RedacaoSettingsEditForm(controlpanel.RegistryEditForm):
    schema = IRedacaoSettings
    label = u"Configurações do Sistema"
    description = u"Gerencie os vocabulários do sistema."


class RedacaoSettingsControlPanel(controlpanel.ControlPanelFormWrapper):
    form = RedacaoSettingsEditForm

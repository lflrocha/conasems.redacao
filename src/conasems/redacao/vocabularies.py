# -*- coding: utf-8 -*-

from plone.registry.interfaces import IRegistry
from zope.component import getUtility
from zope.interface import provider
from zope.schema.interfaces import IVocabularyFactory
from zope.schema.vocabulary import SimpleVocabulary


@provider(IVocabularyFactory)
def TiposPautaVocabulary(context):
    registry = getUtility(IRegistry)

    tipos = registry.get(
        "conasems.redacao.controlpanel.IRedacaoSettings.tipos_pauta",
        []
    )

    return SimpleVocabulary.fromItems([
        (item, item)
        for item in tipos
        if item
    ])


@provider(IVocabularyFactory)
def CanaisVeiculacaoVocabulary(context):
    registry = getUtility(IRegistry)

    canais = registry.get(
        "conasems.redacao.controlpanel.IRedacaoSettings.canais_veiculacao",
        []
    )

    return SimpleVocabulary.fromItems([
        (item, item)
        for item in canais
        if item
    ])


@provider(IVocabularyFactory)
def TiposProdutoVocabulary(context):
    registry = getUtility(IRegistry)

    itens = registry.get(
        "conasems.redacao.controlpanel.IRedacaoSettings.tipos_produto",
        []
    )

    return SimpleVocabulary.fromItems([
        (item, item)
        for item in itens
        if item
    ])

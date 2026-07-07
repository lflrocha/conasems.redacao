# -*- coding: utf-8 -*-

from Products.Five import BrowserView


class EstudioCalendarView(BrowserView):
    """View de calendário das marcações no estúdio."""

    def __call__(self):
        return self.index()

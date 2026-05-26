# -*- coding: utf-8 -*-

from Products.Five import BrowserView


class PautasCalendarView(BrowserView):
    """View de calendário das pautas."""

    def __call__(self):
        return self.index()

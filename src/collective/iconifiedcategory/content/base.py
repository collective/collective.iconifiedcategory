# -*- coding: utf-8 -*-
"""
collective.iconifiedcategory
----------------------------

Created by mpeeters
:license: GPL, see LICENCE.txt for more details.
"""

from collective.iconifiedcategory import _
from plone.autoform import directives as form
from z3c.form.browser.checkbox import CheckBoxFieldWidget
from z3c.form.browser.radio import RadioFieldWidget
from zope import schema
from zope.interface import Interface
from zope.interface import Invalid
from zope.interface import invariant


class ICategorize(Interface):

    predefined_title = schema.TextLine(
        title=_("Predefined title"),
        required=False,
    )

    form.widget("confidential", RadioFieldWidget)
    confidential = schema.Bool(
        title=_("Confidential default"),
        required=False,
        default=False,
    )

    form.widget("to_print", RadioFieldWidget)
    to_print = schema.Bool(
        title=_("To be printed default"),
        required=False,
        default=False,
    )

    form.widget("to_sign", RadioFieldWidget)
    to_sign = schema.Bool(
        title=_("To sign default"),
        required=False,
        default=False,
    )

    form.widget("signed", RadioFieldWidget)
    signed = schema.Bool(
        title=_("Signed default"),
        required=False,
        default=False,
    )

    form.widget("to_approve", RadioFieldWidget)
    to_approve = schema.Bool(
        title=_("To approve default"),
        required=False,
        default=False,
    )

    form.widget("approved", RadioFieldWidget)
    approved = schema.Bool(
        title=_("Approved default"),
        required=False,
        default=False,
    )

    form.widget("publishable", RadioFieldWidget)
    publishable = schema.Bool(
        title=_("Publishable default"),
        required=False,
        default=False,
    )

    form.widget("enabled", RadioFieldWidget)
    enabled = schema.Bool(
        title=_("Enabled?"),
        default=True,
        required=False,
    )

    form.widget("accepted_formats", CheckBoxFieldWidget, multiple="multiple")
    accepted_formats = schema.List(
        title=_("Accepted formats"),
        description=_(
            "Only files of the selected formats may use this category, "
            "every format is accepted when nothing is selected."
        ),
        value_type=schema.Choice(
            vocabulary="collective.iconifiedcategory.accepted_formats_vocabulary"
        ),
        default=[],
        required=False,
    )

    show_preview = schema.Choice(
        title=_("Show preview?"),
        description=_("Show preview description."),
        vocabulary="collective.iconifiedcategory.show_preview_vocabulary",
        default=0,
        required=True,
    )

    @invariant
    def signedInvariant(data):
        """'signed' may only be True if 'to_sign' is True."""
        if data.to_sign is False and data.signed is True:
            raise Invalid(_("'Signed' can not be True when 'To sign?' is False!"))

    @invariant
    def approvedInvariant(data):
        """'approved' may only be True if 'to_approve' is True."""
        if data.to_approve is False and data.approved is True:
            raise Invalid(_("'Approved' can not be True when 'To approve?' is False!"))

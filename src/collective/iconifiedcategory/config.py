# -*- coding: utf-8 -*-

from collections import OrderedDict
from collective.iconifiedcategory.interfaces import IIconifiedCategorySettings
from plone import api


# formats that may be selected in ICategorize.accepted_formats,
# with their title and content types
ACCEPTED_FORMATS = OrderedDict(
    [
        ("pdf", ("Adobe PDF (.pdf)", ("application/pdf",))),
        (
            "odt",
            ("LibreOffice Writer (.odt)", ("application/vnd.oasis.opendocument.text",)),
        ),
        (
            "ods",
            (
                "LibreOffice Calc (.ods)",
                ("application/vnd.oasis.opendocument.spreadsheet",),
            ),
        ),
    ]
)


def get_sort_categorized_tab():
    return api.portal.get_registry_record(
        "sort_categorized_tab", interface=IIconifiedCategorySettings
    )


def get_categorized_childs_infos_columns_threshold():
    return api.portal.get_registry_record(
        "categorized_childs_infos_columns_threshold",
        interface=IIconifiedCategorySettings,
    )


def get_filesizelimit():
    return api.portal.get_registry_record(
        "filesizelimit", interface=IIconifiedCategorySettings
    )


def set_sort_categorized_tab(value):
    return api.portal.set_registry_record(
        "sort_categorized_tab", value, interface=IIconifiedCategorySettings
    )


def set_categorized_childs_infos_columns_threshold(value):
    return api.portal.set_registry_record(
        "categorized_childs_infos_columns_threshold",
        value,
        interface=IIconifiedCategorySettings,
    )


def set_filesizelimit(value):
    return api.portal.set_registry_record(
        "filesizelimit", value, interface=IIconifiedCategorySettings
    )

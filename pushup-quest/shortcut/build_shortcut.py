#!/usr/bin/env python3
"""Build the unsigned "Fitly Health" iPhone Shortcut.

The Shortcut reads today's steps, active calories, exercise minutes, resting
heart rate and last night's sleep from Apple Health, copies them as the
"key: value" text that Fitly's Health tab reads, and shows a notification.

iPhone only imports signed Shortcuts, so sign the output on a Mac:

    shortcuts sign --mode anyone --input "Fitly Health.shortcut" --output "Fitly Health signed.shortcut"

Usage: python3 build_shortcut.py [output path]
"""
import plistlib
import sys
import uuid

OBJ = "\ufffc"  # Shortcuts marks each variable in a text with this character


def new_id():
    return str(uuid.uuid4()).upper()


def enum(value):
    return {"Value": value, "WFSerializationType": "WFStringSubstitutableState"}


def type_filter(health_type, extra=()):
    """The filter block of Find Health Samples: Type is <health_type>, plus any extra rules (all must match)."""
    templates = [{"Operator": 4, "Property": "Type", "Removable": False, "Values": {"Enumeration": enum(health_type)}}]
    templates += list(extra)
    return {
        "WFSerializationType": "WFContentPredicateTableTemplate",
        "Value": {"WFActionParameterFilterPrefix": 1, "WFContentPredicateBoundedDate": False,
                  "WFActionParameterFilterTemplates": templates},
    }


def find_daily_total(health_type, out_id, name):
    """Today's total for a quantity type: group samples by day, newest day first, keep one."""
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.filter.health.quantity",
        "WFWorkflowActionParameters": {
            "UUID": out_id, "CustomOutputName": name,
            "WFContentItemFilter": type_filter(health_type),
            "WFHKSampleFilteringGroupBy": "Day",
            "WFHKSampleFilteringFillMissing": True,
            "WFContentItemSortProperty": "Start Date",
            "WFContentItemSortOrder": "Latest First",
            "WFContentItemLimitEnabled": True,
            "WFContentItemLimitNumber": 1,
        },
    }


def output_ref(out_id, name, aggr=None):
    a = {"Type": "ActionOutput", "OutputUUID": out_id, "OutputName": name}
    if aggr:
        a["Aggrandizements"] = aggr
    return a


def token_string(parts):
    """parts: plain strings and attachment dicts -> a Shortcuts text with variables."""
    s, atts = "", {}
    for p in parts:
        if isinstance(p, str):
            s += p
        else:
            atts["{%d, 1}" % (len(s.encode("utf-16-le")) // 2)] = p  # position counted in UTF-16 units
            s += OBJ
    return {"WFSerializationType": "WFTextTokenString", "Value": {"string": s, "attachmentsByRange": atts}}


def build():
    ids = {k: new_id() for k in ("steps", "active", "exercise", "rhr", "sleepFind", "sleepDur", "sleep", "text")}
    actions = [
        {"WFWorkflowActionIdentifier": "is.workflow.actions.comment",
         "WFWorkflowActionParameters": {"WFCommentActionText":
            "Fitly Health: reads today's Health numbers and copies them for Fitly. "
            "Run it, open Fitly's Health tab, paste and tap Add to Fitly."}},
        find_daily_total("Steps", ids["steps"], "Steps"),
        find_daily_total("Active Energy", ids["active"], "Active Energy"),
        find_daily_total("Exercise Minutes", ids["exercise"], "Exercise Minutes"),
        # Resting heart rate: the newest single reading
        {"WFWorkflowActionIdentifier": "is.workflow.actions.filter.health.quantity",
         "WFWorkflowActionParameters": {
             "UUID": ids["rhr"], "CustomOutputName": "Resting Heart Rate",
             "WFContentItemFilter": type_filter("Resting Heart Rate"),
             "WFContentItemSortProperty": "Start Date", "WFContentItemSortOrder": "Latest First",
             "WFContentItemLimitEnabled": True, "WFContentItemLimitNumber": 1}},
        # Sleep: asleep segments from the last day, their durations added up
        {"WFWorkflowActionIdentifier": "is.workflow.actions.filter.health.quantity",
         "WFWorkflowActionParameters": {
             "UUID": ids["sleepFind"], "CustomOutputName": "Sleep Samples",
             "WFContentItemFilter": type_filter("Sleep Analysis", [
                 {"Operator": 1001, "Property": "Start Date", "Removable": True, "Values": {"Number": 1, "Unit": 16}},
                 {"Operator": 5, "Property": "Value", "Removable": True, "Values": {"Enumeration": enum("In Bed")}},
                 {"Operator": 5, "Property": "Value", "Removable": True, "Values": {"Enumeration": enum("Awake")}},
             ]),
             "WFContentItemSortProperty": "Start Date", "WFContentItemSortOrder": "Latest First"}},
        {"WFWorkflowActionIdentifier": "is.workflow.actions.properties.health.quantity",
         "WFWorkflowActionParameters": {"UUID": ids["sleepDur"], "WFContentItemPropertyName": "Duration"}},
        {"WFWorkflowActionIdentifier": "is.workflow.actions.statistics",
         "WFWorkflowActionParameters": {"UUID": ids["sleep"], "CustomOutputName": "Sleep",
                                        "WFStatisticsOperation": "Sum"}},
        {"WFWorkflowActionIdentifier": "is.workflow.actions.gettext",
         "WFWorkflowActionParameters": {"UUID": ids["text"], "WFTextActionText": token_string([
             "FITLY HEALTH\ndate: ",
             {"Type": "CurrentDate", "Aggrandizements": [{"Type": "WFDateFormatVariableAggrandizement",
                                                          "WFDateFormatStyle": "Custom", "WFDateFormat": "yyyy-MM-dd"}]},
             "\nsteps: ", output_ref(ids["steps"], "Steps"),
             "\nactive: ", output_ref(ids["active"], "Active Energy"),
             "\nexercise: ", output_ref(ids["exercise"], "Exercise Minutes"),
             "\nrhr: ", output_ref(ids["rhr"], "Resting Heart Rate"),
             "\nsleep: ", output_ref(ids["sleep"], "Sleep"),
         ])}},
        {"WFWorkflowActionIdentifier": "is.workflow.actions.setclipboard",
         "WFWorkflowActionParameters": {"WFInput": {"WFSerializationType": "WFTextTokenAttachment",
                                                    "Value": output_ref(ids["text"], "Text")}}},
        {"WFWorkflowActionIdentifier": "is.workflow.actions.notification",
         "WFWorkflowActionParameters": {"WFNotificationActionTitle": "Fitly Health copied",
                                        "WFNotificationActionBody": "Open Fitly's Health tab and paste.",
                                        "WFNotificationActionSound": False}},
    ]
    return {
        "WFWorkflowClientVersion": "2302.0.4",
        "WFWorkflowClientRelease": "2.2.2",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {"WFWorkflowIconStartColor": 2071128575, "WFWorkflowIconGlyphNumber": 59511},
        "WFWorkflowImportQuestions": [],
        "WFWorkflowTypes": [],
        "WFWorkflowInputContentItemClasses": [],
        "WFWorkflowHasShortcutInputVariables": False,
        "WFQuickActionSurfaces": [],
        "WFWorkflowActions": actions,
    }


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "Fitly Health.shortcut"
    with open(out, "wb") as f:
        plistlib.dump(build(), f, fmt=plistlib.FMT_BINARY)
    print("wrote", out)

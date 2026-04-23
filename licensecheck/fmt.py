"""The formatter is reponsible for outputting the list of PackageInfo[s].

Note the PackageInfo has the following attributes, that we can use to build each output format:
- name: str
- version: str
- namever: str
- size: int = -1
- homePage: str
- author: str
- license: ucstr
- licenseCompat: bool
- errorCode: int = 0


The available output formats are defined as follows


- ansi: Plain text output with ANSI color codes for terminal display.
	used for simple, color-coded output on the command line.
- plain: A basic, no-frills plain text format, used when a clean and simple
	textual representation is needed without any additional markup or styling.
- markdown: A lightweight markup language with plain-text formatting syntax. Ideal
	for creating formatted documents that can be easily converted into HTML for web display.
- html: A format suitable for rendering in web browsers. (can be styled with CSS
	for more complex presentation.)
- json: A structured data format. This format representing the list of PackageInfo[s]
	as a JSON object
- csv: A simple, comma-separated values format. widely used in spreadsheets and
	databases for easy import/export of data.

Note that these support the get_filtered_dict method, which allows users
to hide some of the output via the `--hide-output-parameters` cli flag. In addition
these support the show_only_failing method, which allows users
to show only packages that are not compatible with out license via the
`--show-only-failing` cli flag

"""

from __future__ import annotations

import csv
import json
import re
from collections import OrderedDict
from importlib.metadata import PackageNotFoundError, version
from io import StringIO
from pathlib import Path
from typing import Any

import markdown as markdownlib
from rich.console import Console
from rich.table import Table

from licensecheck.types import License, PackageInfo, ucstr

THISDIR = Path(__file__).resolve().parent

try:
	VERSION = version("licensecheck")
except PackageNotFoundError:
	VERSION = "dev"
INFO = {"program": "licensecheck", "version": VERSION, "license": "MIT LICENSE"}


def _printLicense(licenseEnum: License) -> str:
	"""Output a license as plain text.

	:param License licenseEnum: License
	:return str: license of plain text
	"""
	pass


def stripAnsi(string: str) -> str:
	"""Strip ansi codes from a given string.

	Args:
	----
		string (str): string to strip codes from

	Returns:
	-------
		str: plaintext, utf-8 string (safe for writing to files)

	"""
	pass


def ansi(
	myLice: License,
	packages: list[dict[str, Any]],
) -> str:
	"""Format to ansi.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in ansi format
	"""
	pass


def plainText(
	myLice: License,
	packages: list[dict[str, Any]],
) -> str:
	"""Format to plain text.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in plain text format

	"""
	pass


def markdown(
	myLice: License,
	packages: list[dict[str, Any]],
) -> str:
	"""Format to markdown.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in markdown format
	"""
	pass


def html(
	myLice: License,
	packages: list[dict[str, Any]],
) -> str:
	"""Format to html.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in html format
	"""
	pass


def raw(myLice: License, packages: list[dict[str, Any]]) -> str:
	"""Format to json.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in json format
	"""
	pass


def rawCsv(
	myLice: License,
	packages: list[dict[str, Any]],
) -> str:
	"""Format to csv.

	:param License myLice: project license
	:param list[dict[str, Any]] packages: list of PackageCompats to format.
	:return str: string to send to specified output in csv format
	"""
	pass


def fmt(
	format_: str,
	myLice: License,
	packages: list[PackageInfo],
	hide_parameters: list[ucstr] | None = None,
	*,
	show_only_failing: bool = False,
) -> str:
	"""Format to a given format by `format_`.

	:param License myLice: project license
	:param list[PackageInfo] packages: list of PackageCompats to format.
	:param list[ucstr] hide_parameters: list of parameters to ignore in the output.
	:param bool show_only_failing: output only failing packages, defaults to False.
	:return str: string to send to specified output in ansi format
	"""
	hide_parameters = hide_parameters or []
	if show_only_failing:
		packages = [x for x in packages if not x.licenseCompat]

	pkgs: list[dict[str, Any]] = [x.get_filtered_dict(hide_parameters) for x in packages]

	return formatMap.get(format_, plainText)(myLice, pkgs)


formatMap = {
	"json": raw,
	"markdown": markdown,
	"html": html,
	"csv": rawCsv,
	"ansi": ansi,
	"simple": plainText,
}

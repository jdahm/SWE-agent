# TRAJECTORY ANALYSIS

## Instance ID: sphinx-doc__sphinx-8721

## Problem Statement
```
viewcode creates pages for epub even if `viewcode_enable_epub=False` on `make html epub`
**Describe the bug**
viewcode creates pages for epub even if `viewcode_enable_epub=False` on `make html epub`

**To Reproduce**
```
$ make html epub
```

**Expected behavior**
module pages should not be created for epub by default.

**Your project**
No

**Screenshots**
No

**Environment info**
- OS: Mac
- Python version: 3.9.1
- Sphinx version: HEAD of 3.x
- Sphinx extensions:  sphinx.ext.viewcode
- Extra tools: No

**Additional context**
No


```

## STEP 1

### RESPONSE
```
I'll help you identify the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository structure to understand the codebase better.
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let me try a more general search to find all files in the repository:
```

### ACTION
```
find /testbed -type f | sort
```

### OBSERVATION
```
/testbed/.circleci/config.yml
/testbed/.codecov.yml
/testbed/.git/HEAD
/testbed/.git/ORIG_HEAD
/testbed/.git/config
/testbed/.git/description
/testbed/.git/hooks/applypatch-msg.sample
/testbed/.git/hooks/commit-msg.sample
/testbed/.git/hooks/fsmonitor-watchman.sample
/testbed/.git/hooks/post-update.sample
/testbed/.git/hooks/pre-applypatch.sample
/testbed/.git/hooks/pre-commit.sample
/testbed/.git/hooks/pre-merge-commit.sample
/testbed/.git/hooks/pre-push.sample
/testbed/.git/hooks/pre-rebase.sample
/testbed/.git/hooks/pre-receive.sample
/testbed/.git/hooks/prepare-commit-msg.sample
/testbed/.git/hooks/push-to-checkout.sample
/testbed/.git/hooks/update.sample
/testbed/.git/index
/testbed/.git/info/exclude
/testbed/.git/logs/HEAD
/testbed/.git/logs/refs/heads/master
/testbed/.git/objects/pack/pack-cd083edf6add2e1df137cff0888900e9e0594d4b.idx
/testbed/.git/objects/pack/pack-cd083edf6add2e1df137cff0888900e9e0594d4b.pack
/testbed/.git/packed-refs
/testbed/.git/refs/heads/master
/testbed/.github/ISSUE_TEMPLATE/bug_report.md
/testbed/.github/ISSUE_TEMPLATE/config.yml
/testbed/.github/ISSUE_TEMPLATE/feature_request.md
/testbed/.github/PULL_REQUEST_TEMPLATE.md
/testbed/.github/workflows/builddoc.yml
/testbed/.github/workflows/lint.yml
/testbed/.github/workflows/main.yml
/testbed/.github/workflows/nodejs.yml
/testbed/.gitignore
/testbed/.readthedocs.yml
/testbed/AUTHORS
/testbed/CHANGES
/testbed/CHANGES.old
/testbed/CODE_OF_CONDUCT
/testbed/CONTRIBUTING.rst
/testbed/EXAMPLES
/testbed/LICENSE
/testbed/MANIFEST.in
/testbed/Makefile
/testbed/README.rst
/testbed/Sphinx.egg-info/PKG-INFO
/testbed/Sphinx.egg-info/SOURCES.txt
/testbed/Sphinx.egg-info/dependency_links.txt
/testbed/Sphinx.egg-info/entry_points.txt
/testbed/Sphinx.egg-info/not-zip-safe
/testbed/Sphinx.egg-info/requires.txt
/testbed/Sphinx.egg-info/top_level.txt
/testbed/babel.cfg
/testbed/bindep.txt
/testbed/doc/Makefile
/testbed/doc/_static/Makefile
/testbed/doc/_static/bookcover.png
/testbed/doc/_static/conf.py.txt
/testbed/doc/_static/favicon.svg
/testbed/doc/_static/more.png
/testbed/doc/_static/pocoo.png
/testbed/doc/_static/sphinx.png
/testbed/doc/_static/themes/agogo.png
/testbed/doc/_static/themes/alabaster.png
/testbed/doc/_static/themes/bizstyle.png
/testbed/doc/_static/themes/classic.png
/testbed/doc/_static/themes/fullsize/agogo.png
/testbed/doc/_static/themes/fullsize/alabaster.png
/testbed/doc/_static/themes/fullsize/bizstyle.png
/testbed/doc/_static/themes/fullsize/classic.png
/testbed/doc/_static/themes/fullsize/haiku.png
/testbed/doc/_static/themes/fullsize/nature.png
/testbed/doc/_static/themes/fullsize/pyramid.png
/testbed/doc/_static/themes/fullsize/scrolls.png
/testbed/doc/_static/themes/fullsize/sphinx_rtd_theme.png
/testbed/doc/_static/themes/fullsize/sphinxdoc.png
/testbed/doc/_static/themes/fullsize/traditional.png
/testbed/doc/_static/themes/haiku.png
/testbed/doc/_static/themes/nature.png
/testbed/doc/_static/themes/pyramid.png
/testbed/doc/_static/themes/scrolls.png
/testbed/doc/_static/themes/sphinx_rtd_theme.png
/testbed/doc/_static/themes/sphinxdoc.png
/testbed/doc/_static/themes/traditional.png
/testbed/doc/_static/translation.png
/testbed/doc/_static/translation.puml
/testbed/doc/_static/translation.svg
/testbed/doc/_templates/index.html
/testbed/doc/_templates/indexsidebar.html
/testbed/doc/_themes/sphinx13/layout.html
/testbed/doc/_themes/sphinx13/static/bodybg.png
/testbed/doc/_themes/sphinx13/static/footerbg.png
/testbed/doc/_themes/sphinx13/static/headerbg.png
/testbed/doc/_themes/sphinx13/static/listitem.png
/testbed/doc/_themes/sphinx13/static/relbg.png
/testbed/doc/_themes/sphinx13/static/sphinx13.css
/testbed/doc/_themes/sphinx13/static/sphinxheader.png
/testbed/doc/_themes/sphinx13/theme.conf
/testbed/doc/changes.rst
/testbed/doc/conf.py
/testbed/doc/contents.rst
/testbed/doc/develop.rst
/testbed/doc/development/builders.rst
/testbed/doc/development/index.rst
/testbed/doc/development/overview.rst
/testbed/doc/development/theming.rst
/testbed/doc/development/tutorials/examples/README.rst
/testbed/doc/development/tutorials/examples/helloworld.py
/testbed/doc/development/tutorials/examples/recipe.py
/testbed/doc/development/tutorials/examples/todo.py
/testbed/doc/development/tutorials/helloworld.rst
/testbed/doc/development/tutorials/index.rst
/testbed/doc/development/tutorials/recipe.rst
/testbed/doc/development/tutorials/todo.rst
/testbed/doc/examples.rst
/testbed/doc/extdev/appapi.rst
/testbed/doc/extdev/builderapi.rst
/testbed/doc/extdev/collectorapi.rst
/testbed/doc/extdev/deprecated.rst
/testbed/doc/extdev/domainapi.rst
/testbed/doc/extdev/envapi.rst
/testbed/doc/extdev/i18n.rst
/testbed/doc/extdev/index.rst
/testbed/doc/extdev/logging.rst
/testbed/doc/extdev/markupapi.rst
/testbed/doc/extdev/nodes.rst
/testbed/doc/extdev/parserapi.rst
/testbed/doc/extdev/projectapi.rst
/testbed/doc/extdev/utils.rst
/testbed/doc/faq.rst
/testbed/doc/glossary.rst
/testbed/doc/internals/authors.rst
/testbed/doc/internals/code-of-conduct.rst
/testbed/doc/internals/contributing.rst
/testbed/doc/internals/index.rst
/testbed/doc/internals/organization.rst
/testbed/doc/internals/release-process.rst
/testbed/doc/latex.rst
/testbed/doc/make.bat
/testbed/doc/man/index.rst
/testbed/doc/man/sphinx-apidoc.rst
/testbed/doc/man/sphinx-autogen.rst
/testbed/doc/man/sphinx-build.rst
/testbed/doc/man/sphinx-quickstart.rst
/testbed/doc/templating.rst
/testbed/doc/usage/advanced/intl.rst
/testbed/doc/usage/advanced/setuptools.rst
/testbed/doc/usage/advanced/websupport/api.rst
/testbed/doc/usage/advanced/websupport/index.rst
/testbed/doc/usage/advanced/websupport/quickstart.rst
/testbed/doc/usage/advanced/websupport/searchadapters.rst
/testbed/doc/usage/advanced/websupport/storagebackends.rst
/testbed/doc/usage/builders/index.rst
/testbed/doc/usage/configuration.rst
/testbed/doc/usage/extensions/autodoc.rst
/testbed/doc/usage/extensions/autosectionlabel.rst
/testbed/doc/usage/extensions/autosummary.rst
/testbed/doc/usage/extensions/coverage.rst
/testbed/doc/usage/extensions/doctest.rst
/testbed/doc/usage/extensions/duration.rst
/testbed/doc/usage/extensions/example_google.py
/testbed/doc/usage/extensions/example_google.rst
/testbed/doc/usage/extensions/example_numpy.py
/testbed/doc/usage/extensions/example_numpy.rst
/testbed/doc/usage/extensions/extlinks.rst
/testbed/doc/usage/extensions/githubpages.rst
/testbed/doc/usage/extensions/graphviz.rst
/testbed/doc/usage/extensions/ifconfig.rst
/testbed/doc/usage/extensions/imgconverter.rst
/testbed/doc/usage/extensions/index.rst
/testbed/doc/usage/extensions/inheritance.rst
/testbed/doc/usage/extensions/intersphinx.rst
/testbed/doc/usage/extensions/linkcode.rst
/testbed/doc/usage/extensions/math.rst
/testbed/doc/usage/extensions/napoleon.rst
/testbed/doc/usage/extensions/todo.rst
/testbed/doc/usage/extensions/viewcode.rst
/testbed/doc/usage/index.rst
/testbed/doc/usage/installation.rst
/testbed/doc/usage/markdown.rst
/testbed/doc/usage/quickstart.rst
/testbed/doc/usage/restructuredtext/basics.rst
/testbed/doc/usage/restructuredtext/directives.rst
/testbed/doc/usage/restructuredtext/domains.rst
/testbed/doc/usage/restructuredtext/field-lists.rst
/testbed/doc/usage/restructuredtext/index.rst
/testbed/doc/usage/restructuredtext/roles.rst
/testbed/doc/usage/theming.rst
/testbed/karma.conf.js
/testbed/package-lock.json
/testbed/package.json
/testbed/setup.cfg
/testbed/setup.py
/testbed/sphinx/__init__.py
/testbed/sphinx/__main__.py
/testbed/sphinx/__pycache__/__init__.cpython-39.pyc
/testbed/sphinx/__pycache__/deprecation.cpython-39.pyc
/testbed/sphinx/addnodes.py
/testbed/sphinx/application.py
/testbed/sphinx/builders/__init__.py
/testbed/sphinx/builders/_epub_base.py
/testbed/sphinx/builders/applehelp.py
/testbed/sphinx/builders/changes.py
/testbed/sphinx/builders/devhelp.py
/testbed/sphinx/builders/dirhtml.py
/testbed/sphinx/builders/dummy.py
/testbed/sphinx/builders/epub3.py
/testbed/sphinx/builders/gettext.py
/testbed/sphinx/builders/html/__init__.py
/testbed/sphinx/builders/html/transforms.py
/testbed/sphinx/builders/htmlhelp.py
/testbed/sphinx/builders/latex/__init__.py
/testbed/sphinx/builders/latex/constants.py
/testbed/sphinx/builders/latex/nodes.py
/testbed/sphinx/builders/latex/theming.py
/testbed/sphinx/builders/latex/transforms.py
/testbed/sphinx/builders/latex/util.py
/testbed/sphinx/builders/linkcheck.py
/testbed/sphinx/builders/manpage.py
/testbed/sphinx/builders/qthelp.py
/testbed/sphinx/builders/singlehtml.py
/testbed/sphinx/builders/texinfo.py
/testbed/sphinx/builders/text.py
/testbed/sphinx/builders/xml.py
/testbed/sphinx/cmd/__init__.py
/testbed/sphinx/cmd/build.py
/testbed/sphinx/cmd/make_mode.py
/testbed/sphinx/cmd/quickstart.py
/testbed/sphinx/config.py
/testbed/sphinx/deprecation.py
/testbed/sphinx/directives/__init__.py
/testbed/sphinx/directives/code.py
/testbed/sphinx/directives/other.py
/testbed/sphinx/directives/patches.py
/testbed/sphinx/domains/__init__.py
/testbed/sphinx/domains/c.py
/testbed/sphinx/domains/changeset.py
/testbed/sphinx/domains/citation.py
/testbed/sphinx/domains/cpp.py
/testbed/sphinx/domains/index.py
/testbed/sphinx/domains/javascript.py
/testbed/sphinx/domains/math.py
/testbed/sphinx/domains/python.py
/testbed/sphinx/domains/rst.py
/testbed/sphinx/domains/std.py
/testbed/sphinx/environment/__init__.py
/testbed/sphinx/environment/adapters/__init__.py
/testbed/sphinx/environment/adapters/asset.py
/testbed/sphinx/environment/adapters/indexentries.py
/testbed/sphinx/environment/adapters/toctree.py
/testbed/sphinx/environment/collectors/__init__.py
/testbed/sphinx/environment/collectors/asset.py
/testbed/sphinx/environment/collectors/dependencies.py
/testbed/sphinx/environment/collectors/indexentries.py
/testbed/sphinx/environment/collectors/metadata.py
/testbed/sphinx/environment/collectors/title.py
/testbed/sphinx/environment/collectors/toctree.py
/testbed/sphinx/errors.py
/testbed/sphinx/events.py
/testbed/sphinx/ext/__init__.py
/testbed/sphinx/ext/apidoc.py
/testbed/sphinx/ext/autodoc/__init__.py
/testbed/sphinx/ext/autodoc/deprecated.py
/testbed/sphinx/ext/autodoc/directive.py
/testbed/sphinx/ext/autodoc/importer.py
/testbed/sphinx/ext/autodoc/mock.py
/testbed/sphinx/ext/autodoc/type_comment.py
/testbed/sphinx/ext/autodoc/typehints.py
/testbed/sphinx/ext/autosectionlabel.py
/testbed/sphinx/ext/autosummary/__init__.py
/testbed/sphinx/ext/autosummary/generate.py
/testbed/sphinx/ext/autosummary/templates/autosummary/base.rst
/testbed/sphinx/ext/autosummary/templates/autosummary/class.rst
/testbed/sphinx/ext/autosummary/templates/autosummary/module.rst
/testbed/sphinx/ext/coverage.py
/testbed/sphinx/ext/doctest.py
/testbed/sphinx/ext/duration.py
/testbed/sphinx/ext/extlinks.py
/testbed/sphinx/ext/githubpages.py
/testbed/sphinx/ext/graphviz.py
/testbed/sphinx/ext/ifconfig.py
/testbed/sphinx/ext/imgconverter.py
/testbed/sphinx/ext/imgmath.py
/testbed/sphinx/ext/inheritance_diagram.py
/testbed/sphinx/ext/intersphinx.py
/testbed/sphinx/ext/jsmath.py
/testbed/sphinx/ext/linkcode.py
/testbed/sphinx/ext/mathjax.py
/testbed/sphinx/ext/napoleon/__init__.py
/testbed/sphinx/ext/napoleon/docstring.py
/testbed/sphinx/ext/napoleon/iterators.py
/testbed/sphinx/ext/todo.py
/testbed/sphinx/ext/viewcode.py
/testbed/sphinx/extension.py
/testbed/sphinx/highlighting.py
/testbed/sphinx/io.py
/testbed/sphinx/jinja2glue.py
/testbed/sphinx/locale/.tx/config
/testbed/sphinx/locale/__init__.py
/testbed/sphinx/locale/ar/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ar/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ar/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/bg/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/bg/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/bg/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/bn/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/bn/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/bn/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ca/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ca/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ca/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/cak/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/cak/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/cak/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/cs/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/cs/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/cs/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/cy/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/cy/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/cy/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/da/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/da/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/da/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/de/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/de/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/de/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/el/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/el/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/el/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/eo/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/eo/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/eo/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/es/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/es/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/es/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/et/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/et/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/et/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/eu/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/eu/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/eu/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/fa/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/fa/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/fa/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/fi/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/fi/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/fi/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/fr/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/fr/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/fr/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/he/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/he/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/he/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/hi/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/hi/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/hi/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/hi_IN/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/hi_IN/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/hi_IN/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/hr/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/hr/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/hr/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/hu/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/hu/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/hu/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/id/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/id/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/id/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/it/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/it/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/it/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ja/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ja/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ja/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ko/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ko/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ko/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/lt/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/lt/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/lt/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/lv/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/lv/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/lv/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/mk/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/mk/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/mk/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/nb_NO/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/nb_NO/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/nb_NO/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ne/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ne/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ne/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/nl/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/nl/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/nl/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/pl/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/pl/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/pl/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/pt/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/pt/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/pt/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/pt_BR/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/pt_BR/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/pt_BR/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/pt_PT/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/pt_PT/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/pt_PT/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ro/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ro/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ro/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ru/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ru/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ru/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/si/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/si/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/si/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sk/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sk/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sk/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sl/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sl/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sl/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sphinx.pot
/testbed/sphinx/locale/sq/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sq/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sq/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sr/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sr/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sr/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sr@latin/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sr@latin/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sr@latin/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sr_RS/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sr_RS/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sr_RS/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/sv/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/sv/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/sv/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ta/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ta/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ta/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/te/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/te/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/te/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/tr/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/tr/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/tr/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/uk_UA/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/uk_UA/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/uk_UA/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/ur/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/ur/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/ur/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/vi/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/vi/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/vi/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/zh_CN/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/zh_CN/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/zh_CN/LC_MESSAGES/sphinx.po
/testbed/sphinx/locale/zh_TW/LC_MESSAGES/sphinx.js
/testbed/sphinx/locale/zh_TW/LC_MESSAGES/sphinx.mo
/testbed/sphinx/locale/zh_TW/LC_MESSAGES/sphinx.po
/testbed/sphinx/parsers.py
/testbed/sphinx/project.py
/testbed/sphinx/py.typed
/testbed/sphinx/pycode/__init__.py
/testbed/sphinx/pycode/ast.py
/testbed/sphinx/pycode/parser.py
/testbed/sphinx/pygments_styles.py
/testbed/sphinx/registry.py
/testbed/sphinx/roles.py
/testbed/sphinx/search/__init__.py
/testbed/sphinx/search/da.py
/testbed/sphinx/search/de.py
/testbed/sphinx/search/en.py
/testbed/sphinx/search/es.py
/testbed/sphinx/search/fi.py
/testbed/sphinx/search/fr.py
/testbed/sphinx/search/hu.py
/testbed/sphinx/search/it.py
/testbed/sphinx/search/ja.py
/testbed/sphinx/search/jssplitter.py
/testbed/sphinx/search/nl.py
/testbed/sphinx/search/no.py
/testbed/sphinx/search/non-minified-js/danish-stemmer.js
/testbed/sphinx/search/non-minified-js/dutch-stemmer.js
/testbed/sphinx/search/non-minified-js/finnish-stemmer.js
/testbed/sphinx/search/non-minified-js/french-stemmer.js
/testbed/sphinx/search/non-minified-js/german-stemmer.js
/testbed/sphinx/search/non-minified-js/hungarian-stemmer.js
/testbed/sphinx/search/non-minified-js/italian-stemmer.js
/testbed/sphinx/search/non-minified-js/norwegian-stemmer.js
/testbed/sphinx/search/non-minified-js/porter-stemmer.js
/testbed/sphinx/search/non-minified-js/portuguese-stemmer.js
/testbed/sphinx/search/non-minified-js/romanian-stemmer.js
/testbed/sphinx/search/non-minified-js/russian-stemmer.js
/testbed/sphinx/search/non-minified-js/spanish-stemmer.js
/testbed/sphinx/search/non-minified-js/swedish-stemmer.js
/testbed/sphinx/search/non-minified-js/turkish-stemmer.js
/testbed/sphinx/search/pt.py
/testbed/sphinx/search/ro.py
/testbed/sphinx/search/ru.py
/testbed/sphinx/search/sv.py
/testbed/sphinx/search/tr.py
/testbed/sphinx/search/zh.py
/testbed/sphinx/setup_command.py
/testbed/sphinx/templates/apidoc/module.rst_t
/testbed/sphinx/templates/apidoc/package.rst_t
/testbed/sphinx/templates/apidoc/toc.rst_t
/testbed/sphinx/templates/epub3/container.xml
/testbed/sphinx/templates/epub3/content.opf_t
/testbed/sphinx/templates/epub3/mimetype
/testbed/sphinx/templates/epub3/nav.xhtml_t
/testbed/sphinx/templates/epub3/toc.ncx_t
/testbed/sphinx/templates/gettext/message.pot_t
/testbed/sphinx/templates/graphviz/graphviz.css
/testbed/sphinx/templates/htmlhelp/project.hhc
/testbed/sphinx/templates/htmlhelp/project.hhp
/testbed/sphinx/templates/htmlhelp/project.stp
/testbed/sphinx/templates/imgmath/preview.tex_t
/testbed/sphinx/templates/imgmath/template.tex_t
/testbed/sphinx/templates/latex/latex.tex_t
/testbed/sphinx/templates/latex/longtable.tex_t
/testbed/sphinx/templates/latex/sphinxmessages.sty_t
/testbed/sphinx/templates/latex/tabular.tex_t
/testbed/sphinx/templates/latex/tabulary.tex_t
/testbed/sphinx/templates/quickstart/Makefile.new_t
/testbed/sphinx/templates/quickstart/Makefile_t
/testbed/sphinx/templates/quickstart/conf.py_t
/testbed/sphinx/templates/quickstart/make.bat.new_t
/testbed/sphinx/templates/quickstart/make.bat_t
/testbed/sphinx/templates/quickstart/master_doc.rst_t
/testbed/sphinx/templates/texinfo/Makefile
/testbed/sphinx/testing/__init__.py
/testbed/sphinx/testing/comparer.py
/testbed/sphinx/testing/fixtures.py
/testbed/sphinx/testing/path.py
/testbed/sphinx/testing/restructuredtext.py
/testbed/sphinx/testing/util.py
/testbed/sphinx/texinputs/LICRcyr2utf8.xdy
/testbed/sphinx/texinputs/LICRlatin2utf8.xdy
/testbed/sphinx/texinputs/LatinRules.xdy
/testbed/sphinx/texinputs/Makefile_t
/testbed/sphinx/texinputs/footnotehyper-sphinx.sty
/testbed/sphinx/texinputs/latexmkjarc_t
/testbed/sphinx/texinputs/latexmkrc_t
/testbed/sphinx/texinputs/make.bat_t
/testbed/sphinx/texinputs/python.ist
/testbed/sphinx/texinputs/sphinx.sty
/testbed/sphinx/texinputs/sphinx.xdy
/testbed/sphinx/texinputs/sphinxcyrillic.sty
/testbed/sphinx/texinputs/sphinxhowto.cls
/testbed/sphinx/texinputs/sphinxmanual.cls
/testbed/sphinx/texinputs/sphinxmulticell.sty
/testbed/sphinx/texinputs_win/Makefile_t
/testbed/sphinx/themes/agogo/layout.html
/testbed/sphinx/themes/agogo/static/agogo.css_t
/testbed/sphinx/themes/agogo/static/bgfooter.png
/testbed/sphinx/themes/agogo/static/bgtop.png
/testbed/sphinx/themes/agogo/theme.conf
/testbed/sphinx/themes/basic/changes/frameset.html
/testbed/sphinx/themes/basic/changes/rstsource.html
/testbed/sphinx/themes/basic/changes/versionchanges.html
/testbed/sphinx/themes/basic/defindex.html
/testbed/sphinx/themes/basic/domainindex.html
/testbed/sphinx/themes/basic/genindex-single.html
/testbed/sphinx/themes/basic/genindex-split.html
/testbed/sphinx/themes/basic/genindex.html
/testbed/sphinx/themes/basic/globaltoc.html
/testbed/sphinx/themes/basic/layout.html
/testbed/sphinx/themes/basic/localtoc.html
/testbed/sphinx/themes/basic/opensearch.xml
/testbed/sphinx/themes/basic/page.html
/testbed/sphinx/themes/basic/relations.html
/testbed/sphinx/themes/basic/search.html
/testbed/sphinx/themes/basic/searchbox.html
/testbed/sphinx/themes/basic/sourcelink.html
/testbed/sphinx/themes/basic/static/basic.css_t
/testbed/sphinx/themes/basic/static/doctools.js
/testbed/sphinx/themes/basic/static/documentation_options.js_t
/testbed/sphinx/themes/basic/static/file.png
/testbed/sphinx/themes/basic/static/jquery-3.5.1.js
/testbed/sphinx/themes/basic/static/jquery.js
/testbed/sphinx/themes/basic/static/language_data.js_t
/testbed/sphinx/themes/basic/static/minus.png
/testbed/sphinx/themes/basic/static/plus.png
/testbed/sphinx/themes/basic/static/searchtools.js
/testbed/sphinx/themes/basic/static/underscore-1.3.1.js
/testbed/sphinx/themes/basic/static/underscore.js
/testbed/sphinx/themes/basic/theme.conf
/testbed/sphinx/themes/bizstyle/layout.html
/testbed/sphinx/themes/bizstyle/static/background_b01.png
/testbed/sphinx/themes/bizstyle/static/bizstyle.css_t
/testbed/sphinx/themes/bizstyle/static/bizstyle.js_t
/testbed/sphinx/themes/bizstyle/static/css3-mediaqueries.js
/testbed/sphinx/themes/bizstyle/static/css3-mediaqueries_src.js
/testbed/sphinx/themes/bizstyle/theme.conf
/testbed/sphinx/themes/classic/layout.html
/testbed/sphinx/themes/classic/static/classic.css_t
/testbed/sphinx/themes/classic/static/sidebar.js_t
/testbed/sphinx/themes/classic/theme.conf
/testbed/sphinx/themes/default/static/default.css
/testbed/sphinx/themes/default/theme.conf
/testbed/sphinx/themes/epub/epub-cover.html
/testbed/sphinx/themes/epub/layout.html
/testbed/sphinx/themes/epub/static/epub.css_t
/testbed/sphinx/themes/epub/theme.conf
/testbed/sphinx/themes/haiku/layout.html
/testbed/sphinx/themes/haiku/static/alert_info_32.png
/testbed/sphinx/themes/haiku/static/alert_warning_32.png
/testbed/sphinx/themes/haiku/static/bg-page.png
/testbed/sphinx/themes/haiku/static/bullet_orange.png
/testbed/sphinx/themes/haiku/static/haiku.css_t
/testbed/sphinx/themes/haiku/theme.conf
/testbed/sphinx/themes/nature/static/nature.css_t
/testbed/sphinx/themes/nature/theme.conf
/testbed/sphinx/themes/nonav/layout.html
/testbed/sphinx/themes/nonav/static/nonav.css
/testbed/sphinx/themes/nonav/theme.conf
/testbed/sphinx/themes/pyramid/layout.html
/testbed/sphinx/themes/pyramid/static/dialog-note.png
/testbed/sphinx/themes/pyramid/static/dialog-seealso.png
/testbed/sphinx/themes/pyramid/static/dialog-todo.png
/testbed/sphinx/themes/pyramid/static/dialog-topic.png
/testbed/sphinx/themes/pyramid/static/dialog-warning.png
/testbed/sphinx/themes/pyramid/static/epub.css
/testbed/sphinx/themes/pyramid/static/footerbg.png
/testbed/sphinx/themes/pyramid/static/headerbg.png
/testbed/sphinx/themes/pyramid/static/ie6.css
/testbed/sphinx/themes/pyramid/static/middlebg.png
/testbed/sphinx/themes/pyramid/static/pyramid.css_t
/testbed/sphinx/themes/pyramid/static/transparent.gif
/testbed/sphinx/themes/pyramid/theme.conf
/testbed/sphinx/themes/scrolls/artwork/logo.svg
/testbed/sphinx/themes/scrolls/layout.html
/testbed/sphinx/themes/scrolls/static/darkmetal.png
/testbed/sphinx/themes/scrolls/static/headerbg.png
/testbed/sphinx/themes/scrolls/static/logo.png
/testbed/sphinx/themes/scrolls/static/metal.png
/testbed/sphinx/themes/scrolls/static/navigation.png
/testbed/sphinx/themes/scrolls/static/print.css
/testbed/sphinx/themes/scrolls/static/scrolls.css_t
/testbed/sphinx/themes/scrolls/static/theme_extras.js
/testbed/sphinx/themes/scrolls/static/watermark.png
/testbed/sphinx/themes/scrolls/static/watermark_blur.png
/testbed/sphinx/themes/scrolls/theme.conf
/testbed/sphinx/themes/sphinxdoc/static/contents.png
/testbed/sphinx/themes/sphinxdoc/static/navigation.png
/testbed/sphinx/themes/sphinxdoc/static/sphinxdoc.css_t
/testbed/sphinx/themes/sphinxdoc/theme.conf
/testbed/sphinx/themes/traditional/static/traditional.css_t
/testbed/sphinx/themes/traditional/theme.conf
/testbed/sphinx/theming.py
/testbed/sphinx/transforms/__init__.py
/testbed/sphinx/transforms/compact_bullet_list.py
/testbed/sphinx/transforms/i18n.py
/testbed/sphinx/transforms/post_transforms/__init__.py
/testbed/sphinx/transforms/post_transforms/code.py
/testbed/sphinx/transforms/post_transforms/images.py
/testbed/sphinx/transforms/references.py
/testbed/sphinx/util/__init__.py
/testbed/sphinx/util/build_phase.py
/testbed/sphinx/util/cfamily.py
/testbed/sphinx/util/compat.py
/testbed/sphinx/util/console.py
/testbed/sphinx/util/docfields.py
/testbed/sphinx/util/docstrings.py
/testbed/sphinx/util/docutils.py
/testbed/sphinx/util/fileutil.py
/testbed/sphinx/util/i18n.py
/testbed/sphinx/util/images.py
/testbed/sphinx/util/inspect.py
/testbed/sphinx/util/inventory.py
/testbed/sphinx/util/jsdump.py
/testbed/sphinx/util/jsonimpl.py
/testbed/sphinx/util/logging.py
/testbed/sphinx/util/matching.py
/testbed/sphinx/util/math.py
/testbed/sphinx/util/nodes.py
/testbed/sphinx/util/osutil.py
/testbed/sphinx/util/parallel.py
/testbed/sphinx/util/png.py
/testbed/sphinx/util/pycompat.py
/testbed/sphinx/util/requests.py
/testbed/sphinx/util/rst.py
/testbed/sphinx/util/smartypants.py
/testbed/sphinx/util/stemmer/__init__.py
/testbed/sphinx/util/stemmer/porter.py
/testbed/sphinx/util/tags.py
/testbed/sphinx/util/template.py
/testbed/sphinx/util/texescape.py
/testbed/sphinx/util/typing.py
/testbed/sphinx/versioning.py
/testbed/sphinx/writers/__init__.py
/testbed/sphinx/writers/html.py
/testbed/sphinx/writers/html5.py
/testbed/sphinx/writers/latex.py
/testbed/sphinx/writers/manpage.py
/testbed/sphinx/writers/texinfo.py
/testbed/sphinx/writers/text.py
/testbed/sphinx/writers/xml.py
/testbed/tests/__init__.py
/testbed/tests/certs/cert.pem
/testbed/tests/conftest.py
/testbed/tests/ext_napoleon_pep526_data_google.py
/testbed/tests/ext_napoleon_pep526_data_numpy.py
/testbed/tests/js/doctools.js
/testbed/tests/roots/test-add_enumerable_node/conf.py
/testbed/tests/roots/test-add_enumerable_node/enumerable_node.py
/testbed/tests/roots/test-add_enumerable_node/index.rst
/testbed/tests/roots/test-add_enumerable_node/rimg.png
/testbed/tests/roots/test-add_source_parser-conflicts-with-users-setting/conf.py
/testbed/tests/roots/test-add_source_parser-conflicts-with-users-setting/source_parser.py
/testbed/tests/roots/test-add_source_parser/conf.py
/testbed/tests/roots/test-add_source_parser/source_parser.py
/testbed/tests/roots/test-api-set-translator/conf.py
/testbed/tests/roots/test-api-set-translator/index.rst
/testbed/tests/roots/test-api-set-translator/nonext/conf.py
/testbed/tests/roots/test-api-set-translator/translator.py
/testbed/tests/roots/test-apidoc-pep420/a/b/c/__init__.py
/testbed/tests/roots/test-apidoc-pep420/a/b/c/d.py
/testbed/tests/roots/test-apidoc-pep420/a/b/e/__init__.py
/testbed/tests/roots/test-apidoc-pep420/a/b/e/f.py
/testbed/tests/roots/test-apidoc-pep420/a/b/x/y.py
/testbed/tests/roots/test-apidoc-subpackage-in-toc/parent/__init__.py
/testbed/tests/roots/test-apidoc-subpackage-in-toc/parent/child/__init__.py
/testbed/tests/roots/test-apidoc-subpackage-in-toc/parent/child/foo.py
/testbed/tests/roots/test-apidoc-toc/mypackage/__init__.py
/testbed/tests/roots/test-apidoc-toc/mypackage/main.py
/testbed/tests/roots/test-apidoc-toc/mypackage/no_init/foo.py
/testbed/tests/roots/test-apidoc-toc/mypackage/resource/__init__.py
/testbed/tests/roots/test-apidoc-toc/mypackage/resource/resource.txt
/testbed/tests/roots/test-apidoc-toc/mypackage/something/__init__.py
/testbed/tests/roots/test-apidoc-trailing-underscore/package_/__init__.py
/testbed/tests/roots/test-apidoc-trailing-underscore/package_/module_.py
/testbed/tests/roots/test-autosummary/conf.py
/testbed/tests/roots/test-autosummary/dummy_module.py
/testbed/tests/roots/test-autosummary/index.rst
/testbed/tests/roots/test-autosummary/sphinx.rst
/testbed/tests/roots/test-autosummary/underscore_module_.py
/testbed/tests/roots/test-basic/conf.py
/testbed/tests/roots/test-basic/index.rst
/testbed/tests/roots/test-build-html-translator/conf.py
/testbed/tests/roots/test-build-html-translator/index.rst
/testbed/tests/roots/test-build-text/conf.py
/testbed/tests/roots/test-build-text/doc1.txt
/testbed/tests/roots/test-build-text/doc2.txt
/testbed/tests/roots/test-build-text/index.txt
/testbed/tests/roots/test-build-text/lineblock.txt
/testbed/tests/roots/test-build-text/listitems.txt
/testbed/tests/roots/test-build-text/maxwidth.txt
/testbed/tests/roots/test-build-text/nonascii_maxwidth.txt
/testbed/tests/roots/test-build-text/nonascii_table.txt
/testbed/tests/roots/test-build-text/nonascii_title.txt
/testbed/tests/roots/test-build-text/table.txt
/testbed/tests/roots/test-build-text/table_colspan.txt
/testbed/tests/roots/test-build-text/table_colspan_and_rowspan.txt
/testbed/tests/roots/test-build-text/table_colspan_left.txt
/testbed/tests/roots/test-build-text/table_rowspan.txt
/testbed/tests/roots/test-builder-dirhtml/bar.rst
/testbed/tests/roots/test-builder-dirhtml/conf.py
/testbed/tests/roots/test-builder-dirhtml/foo/foo_1.rst
/testbed/tests/roots/test-builder-dirhtml/foo/foo_2.rst
/testbed/tests/roots/test-builder-dirhtml/foo/index.rst
/testbed/tests/roots/test-builder-dirhtml/index.rst
/testbed/tests/roots/test-builder-gettext-dont-rebuild-mo/bom.rst
/testbed/tests/roots/test-builder-gettext-dont-rebuild-mo/conf.py
/testbed/tests/roots/test-builder-gettext-dont-rebuild-mo/index.rst
/testbed/tests/roots/test-builder-gettext-dont-rebuild-mo/xx/LC_MESSAGES/bom.po
/testbed/tests/roots/test-changes/base.rst
/testbed/tests/roots/test-changes/c-api.rst
/testbed/tests/roots/test-changes/conf.py
/testbed/tests/roots/test-changes/contents.rst
/testbed/tests/roots/test-changes/library/utils.rst
/testbed/tests/roots/test-circular/conf.py
/testbed/tests/roots/test-circular/index.rst
/testbed/tests/roots/test-circular/sub.rst
/testbed/tests/roots/test-config/conf.py
/testbed/tests/roots/test-correct-year/conf.py
/testbed/tests/roots/test-correct-year/index.rst
/testbed/tests/roots/test-default_role/conf.py
/testbed/tests/roots/test-default_role/foo.rst
/testbed/tests/roots/test-default_role/index.rst
/testbed/tests/roots/test-directive-code/caption.rst
/testbed/tests/roots/test-directive-code/classes.rst
/testbed/tests/roots/test-directive-code/conf.py
/testbed/tests/roots/test-directive-code/emphasize.rst
/testbed/tests/roots/test-directive-code/empty.inc
/testbed/tests/roots/test-directive-code/error.inc
/testbed/tests/roots/test-directive-code/force.rst
/testbed/tests/roots/test-directive-code/highlight.rst
/testbed/tests/roots/test-directive-code/index.rst
/testbed/tests/roots/test-directive-code/linenos.rst
/testbed/tests/roots/test-directive-code/linenothreshold.rst
/testbed/tests/roots/test-directive-code/literal-diff.inc
/testbed/tests/roots/test-directive-code/literal-short.inc
/testbed/tests/roots/test-directive-code/literal.inc
/testbed/tests/roots/test-directive-code/namedblocks.rst
/testbed/tests/roots/test-directive-code/py-decorators.inc
/testbed/tests/roots/test-directive-code/py-decorators.rst
/testbed/tests/roots/test-directive-code/python.rst
/testbed/tests/roots/test-directive-code/target.py
/testbed/tests/roots/test-directive-only/conf.py
/testbed/tests/roots/test-directive-only/index.rst
/testbed/tests/roots/test-directive-only/only.rst
/testbed/tests/roots/test-directives-raw/conf.py
/testbed/tests/roots/test-directives-raw/index.rst
/testbed/tests/roots/test-docutilsconf/conf.py
/testbed/tests/roots/test-docutilsconf/docutils.conf
/testbed/tests/roots/test-docutilsconf/index.rst
/testbed/tests/roots/test-domain-c-intersphinx/conf.py
/testbed/tests/roots/test-domain-c-intersphinx/index.rst
/testbed/tests/roots/test-domain-c/anon-dup-decl.rst
/testbed/tests/roots/test-domain-c/conf.py
/testbed/tests/roots/test-domain-c/function_param_target.rst
/testbed/tests/roots/test-domain-c/index.rst
/testbed/tests/roots/test-domain-c/namespace.rst
/testbed/tests/roots/test-domain-c/semicolon.rst
/testbed/tests/roots/test-domain-cpp-intersphinx/conf.py
/testbed/tests/roots/test-domain-cpp-intersphinx/index.rst
/testbed/tests/roots/test-domain-cpp/anon-dup-decl.rst
/testbed/tests/roots/test-domain-cpp/any-role.rst
/testbed/tests/roots/test-domain-cpp/backslash.rst
/testbed/tests/roots/test-domain-cpp/conf.py
/testbed/tests/roots/test-domain-cpp/index.rst
/testbed/tests/roots/test-domain-cpp/lookup-key-overload.rst
/testbed/tests/roots/test-domain-cpp/multi-decl-lookup.rst
/testbed/tests/roots/test-domain-cpp/roles-targets-ok.rst
/testbed/tests/roots/test-domain-cpp/roles-targets-warn.rst
/testbed/tests/roots/test-domain-cpp/roles.rst
/testbed/tests/roots/test-domain-cpp/roles2.rst
/testbed/tests/roots/test-domain-cpp/semicolon.rst
/testbed/tests/roots/test-domain-cpp/warn-template-param-qualified-name.rst
/testbed/tests/roots/test-domain-cpp/xref_consistency.rst
/testbed/tests/roots/test-domain-js/conf.py
/testbed/tests/roots/test-domain-js/index.rst
/testbed/tests/roots/test-domain-js/module.rst
/testbed/tests/roots/test-domain-js/roles.rst
/testbed/tests/roots/test-domain-py-xref-warning/conf.py
/testbed/tests/roots/test-domain-py-xref-warning/index.rst
/testbed/tests/roots/test-domain-py/abbr.rst
/testbed/tests/roots/test-domain-py/conf.py
/testbed/tests/roots/test-domain-py/index.rst
/testbed/tests/roots/test-domain-py/module.rst
/testbed/tests/roots/test-domain-py/module_option.rst
/testbed/tests/roots/test-domain-py/roles.rst
/testbed/tests/roots/test-double-inheriting-theme/base_themes_dir/base_theme1/theme.conf
/testbed/tests/roots/test-double-inheriting-theme/base_themes_dir/base_theme2/theme.conf
/testbed/tests/roots/test-double-inheriting-theme/conf.py
/testbed/tests/roots/test-double-inheriting-theme/index.rst
/testbed/tests/roots/test-epub-anchor-id/conf.py
/testbed/tests/roots/test-epub-anchor-id/index.rst
/testbed/tests/roots/test-ext-autodoc/autodoc_dummy_bar.py
/testbed/tests/roots/test-ext-autodoc/autodoc_dummy_module.py
/testbed/tests/roots/test-ext-autodoc/bug2437/__init__.py
/testbed/tests/roots/test-ext-autodoc/bug2437/autodoc_dummy_foo.py
/testbed/tests/roots/test-ext-autodoc/conf.py
/testbed/tests/roots/test-ext-autodoc/index.rst
/testbed/tests/roots/test-ext-autodoc/target/TYPE_CHECKING.py
/testbed/tests/roots/test-ext-autodoc/target/__init__.py
/testbed/tests/roots/test-ext-autodoc/target/abstractmethods.py
/testbed/tests/roots/test-ext-autodoc/target/annotated.py
/testbed/tests/roots/test-ext-autodoc/target/annotations.py
/testbed/tests/roots/test-ext-autodoc/target/autoclass_content.py
/testbed/tests/roots/test-ext-autodoc/target/bound_method.py
/testbed/tests/roots/test-ext-autodoc/target/cached_property.py
/testbed/tests/roots/test-ext-autodoc/target/callable.py
/testbed/tests/roots/test-ext-autodoc/target/classes.py
/testbed/tests/roots/test-ext-autodoc/target/coroutine.py
/testbed/tests/roots/test-ext-autodoc/target/cython.pyx
/testbed/tests/roots/test-ext-autodoc/target/decorator.py
/testbed/tests/roots/test-ext-autodoc/target/descriptor.py
/testbed/tests/roots/test-ext-autodoc/target/docstring_signature.py
/testbed/tests/roots/test-ext-autodoc/target/empty_all.py
/testbed/tests/roots/test-ext-autodoc/target/enums.py
/testbed/tests/roots/test-ext-autodoc/target/final.py
/testbed/tests/roots/test-ext-autodoc/target/functions.py
/testbed/tests/roots/test-ext-autodoc/target/generic_class.py
/testbed/tests/roots/test-ext-autodoc/target/genericalias.py
/testbed/tests/roots/test-ext-autodoc/target/hide_value.py
/testbed/tests/roots/test-ext-autodoc/target/imported_members.py
/testbed/tests/roots/test-ext-autodoc/target/inheritance.py
/testbed/tests/roots/test-ext-autodoc/target/instance_variable.py
/testbed/tests/roots/test-ext-autodoc/target/methods.py
/testbed/tests/roots/test-ext-autodoc/target/name_conflict/__init__.py
/testbed/tests/roots/test-ext-autodoc/target/name_conflict/foo.py
/testbed/tests/roots/test-ext-autodoc/target/name_mangling.py
/testbed/tests/roots/test-ext-autodoc/target/need_mocks.py
/testbed/tests/roots/test-ext-autodoc/target/overload.py
/testbed/tests/roots/test-ext-autodoc/target/overload2.py
/testbed/tests/roots/test-ext-autodoc/target/partialfunction.py
/testbed/tests/roots/test-ext-autodoc/target/partialmethod.py
/testbed/tests/roots/test-ext-autodoc/target/pep570.py
/testbed/tests/roots/test-ext-autodoc/target/private.py
/testbed/tests/roots/test-ext-autodoc/target/process_docstring.py
/testbed/tests/roots/test-ext-autodoc/target/singledispatch.py
/testbed/tests/roots/test-ext-autodoc/target/singledispatchmethod.py
/testbed/tests/roots/test-ext-autodoc/target/slots.py
/testbed/tests/roots/test-ext-autodoc/target/sort_by_all.py
/testbed/tests/roots/test-ext-autodoc/target/typed_vars.py
/testbed/tests/roots/test-ext-autodoc/target/typehints.py
/testbed/tests/roots/test-ext-autodoc/target/typevar.py
/testbed/tests/roots/test-ext-autodoc/target/wrappedfunction.py
/testbed/tests/roots/test-ext-autosectionlabel-prefix-document/conf.py
/testbed/tests/roots/test-ext-autosectionlabel-prefix-document/index.rst
/testbed/tests/roots/test-ext-autosectionlabel/conf.py
/testbed/tests/roots/test-ext-autosectionlabel/index.rst
/testbed/tests/roots/test-ext-autosummary-filename-map/autosummary_dummy_module.py
/testbed/tests/roots/test-ext-autosummary-filename-map/conf.py
/testbed/tests/roots/test-ext-autosummary-filename-map/index.rst
/testbed/tests/roots/test-ext-autosummary-imported_members/autosummary_dummy_package/__init__.py
/testbed/tests/roots/test-ext-autosummary-imported_members/autosummary_dummy_package/autosummary_dummy_module.py
/testbed/tests/roots/test-ext-autosummary-imported_members/conf.py
/testbed/tests/roots/test-ext-autosummary-imported_members/index.rst
/testbed/tests/roots/test-ext-autosummary-mock_imports/conf.py
/testbed/tests/roots/test-ext-autosummary-mock_imports/foo.py
/testbed/tests/roots/test-ext-autosummary-mock_imports/index.rst
/testbed/tests/roots/test-ext-autosummary-recursive/conf.py
/testbed/tests/roots/test-ext-autosummary-recursive/index.rst
/testbed/tests/roots/test-ext-autosummary-recursive/package/__init__.py
/testbed/tests/roots/test-ext-autosummary-recursive/package/module.py
/testbed/tests/roots/test-ext-autosummary-recursive/package/module_importfail.py
/testbed/tests/roots/test-ext-autosummary-recursive/package/package/__init__.py
/testbed/tests/roots/test-ext-autosummary-recursive/package/package/module.py
/testbed/tests/roots/test-ext-autosummary-recursive/package2/__init__.py
/testbed/tests/roots/test-ext-autosummary-recursive/package2/module.py
/testbed/tests/roots/test-ext-autosummary-skip-member/conf.py
/testbed/tests/roots/test-ext-autosummary-skip-member/index.rst
/testbed/tests/roots/test-ext-autosummary-skip-member/target.py
/testbed/tests/roots/test-ext-autosummary-template/_templates/empty.rst
/testbed/tests/roots/test-ext-autosummary-template/conf.py
/testbed/tests/roots/test-ext-autosummary-template/index.rst
/testbed/tests/roots/test-ext-autosummary-template/target.py
/testbed/tests/roots/test-ext-autosummary/autosummary_dummy_module.py
/testbed/tests/roots/test-ext-autosummary/autosummary_importfail.py
/testbed/tests/roots/test-ext-autosummary/conf.py
/testbed/tests/roots/test-ext-autosummary/index.rst
/testbed/tests/roots/test-ext-coverage/conf.py
/testbed/tests/roots/test-ext-coverage/coverage_ignored.py
/testbed/tests/roots/test-ext-coverage/coverage_not_ignored.py
/testbed/tests/roots/test-ext-coverage/index.rst
/testbed/tests/roots/test-ext-doctest-skipif/conf.py
/testbed/tests/roots/test-ext-doctest-skipif/skipif.txt
/testbed/tests/roots/test-ext-doctest-with-autodoc/conf.py
/testbed/tests/roots/test-ext-doctest-with-autodoc/dir/__init__.py
/testbed/tests/roots/test-ext-doctest-with-autodoc/dir/bar.py
/testbed/tests/roots/test-ext-doctest-with-autodoc/dir/inner.rst
/testbed/tests/roots/test-ext-doctest-with-autodoc/foo.py
/testbed/tests/roots/test-ext-doctest-with-autodoc/index.rst
/testbed/tests/roots/test-ext-doctest/conf.py
/testbed/tests/roots/test-ext-doctest/doctest.txt
/testbed/tests/roots/test-ext-githubpages/conf.py
/testbed/tests/roots/test-ext-githubpages/index.rst
/testbed/tests/roots/test-ext-graphviz/conf.py
/testbed/tests/roots/test-ext-graphviz/graph.dot
/testbed/tests/roots/test-ext-graphviz/graph.xx.dot
/testbed/tests/roots/test-ext-graphviz/index.rst
/testbed/tests/roots/test-ext-ifconfig/conf.py
/testbed/tests/roots/test-ext-ifconfig/index.rst
/testbed/tests/roots/test-ext-imgconverter/conf.py
/testbed/tests/roots/test-ext-imgconverter/index.rst
/testbed/tests/roots/test-ext-imgconverter/svgimg.svg
/testbed/tests/roots/test-ext-inheritance_diagram/conf.py
/testbed/tests/roots/test-ext-inheritance_diagram/example/__init__.py
/testbed/tests/roots/test-ext-inheritance_diagram/example/sphinx.py
/testbed/tests/roots/test-ext-inheritance_diagram/index.rst
/testbed/tests/roots/test-ext-inheritance_diagram/test.py
/testbed/tests/roots/test-ext-intersphinx-cppdomain/conf.py
/testbed/tests/roots/test-ext-intersphinx-cppdomain/index.rst
/testbed/tests/roots/test-ext-math-compat/conf.py
/testbed/tests/roots/test-ext-math-compat/index.rst
/testbed/tests/roots/test-ext-math-simple/conf.py
/testbed/tests/roots/test-ext-math-simple/index.rst
/testbed/tests/roots/test-ext-math/conf.py
/testbed/tests/roots/test-ext-math/index.rst
/testbed/tests/roots/test-ext-math/math.rst
/testbed/tests/roots/test-ext-math/nomath.rst
/testbed/tests/roots/test-ext-math/page.rst
/testbed/tests/roots/test-ext-todo/bar.rst
/testbed/tests/roots/test-ext-todo/conf.py
/testbed/tests/roots/test-ext-todo/foo.rst
/testbed/tests/roots/test-ext-todo/index.rst
/testbed/tests/roots/test-ext-viewcode-find/conf.py
/testbed/tests/roots/test-ext-viewcode-find/index.rst
/testbed/tests/roots/test-ext-viewcode-find/not_a_package/__init__.py
/testbed/tests/roots/test-ext-viewcode-find/not_a_package/submodule.py
/testbed/tests/roots/test-ext-viewcode/conf.py
/testbed/tests/roots/test-ext-viewcode/index.rst
/testbed/tests/roots/test-ext-viewcode/objects.rst
/testbed/tests/roots/test-ext-viewcode/spam/__init__.py
/testbed/tests/roots/test-ext-viewcode/spam/mod1.py
/testbed/tests/roots/test-ext-viewcode/spam/mod2.py
/testbed/tests/roots/test-ext-viewcode/spam/mod3.py
/testbed/tests/roots/test-extensions/conf.py
/testbed/tests/roots/test-extensions/read_parallel.py
/testbed/tests/roots/test-extensions/read_serial.py
/testbed/tests/roots/test-extensions/write_parallel.py
/testbed/tests/roots/test-extensions/write_serial.py
/testbed/tests/roots/test-footnotes/bar.rst
/testbed/tests/roots/test-footnotes/baz.rst
/testbed/tests/roots/test-footnotes/conf.py
/testbed/tests/roots/test-footnotes/index.rst
/testbed/tests/roots/test-footnotes/rimg.png
/testbed/tests/roots/test-gettext-template/_templates/template1.html
/testbed/tests/roots/test-gettext-template/_templates/template2.html
/testbed/tests/roots/test-gettext-template/conf.py
/testbed/tests/roots/test-gettext-template/index.rst
/testbed/tests/roots/test-glossary/conf.py
/testbed/tests/roots/test-glossary/index.rst
/testbed/tests/roots/test-highlight_options/conf.py
/testbed/tests/roots/test-highlight_options/index.rst
/testbed/tests/roots/test-html_assets/conf.py
/testbed/tests/roots/test-html_assets/extra/.htaccess
/testbed/tests/roots/test-html_assets/extra/.htpasswd
/testbed/tests/roots/test-html_assets/extra/API.html_t
/testbed/tests/roots/test-html_assets/extra/css/style.css
/testbed/tests/roots/test-html_assets/extra/index.rst
/testbed/tests/roots/test-html_assets/extra/rimg.png
/testbed/tests/roots/test-html_assets/extra/subdir/.htaccess
/testbed/tests/roots/test-html_assets/extra/subdir/.htpasswd
/testbed/tests/roots/test-html_assets/index.rst
/testbed/tests/roots/test-html_assets/static/.htaccess
/testbed/tests/roots/test-html_assets/static/.htpasswd
/testbed/tests/roots/test-html_assets/static/API.html_t
/testbed/tests/roots/test-html_assets/static/css/style.css
/testbed/tests/roots/test-html_assets/static/index.rst
/testbed/tests/roots/test-html_assets/static/js/custom.js
/testbed/tests/roots/test-html_assets/static/rimg.png
/testbed/tests/roots/test-html_assets/static/subdir/.htaccess
/testbed/tests/roots/test-html_assets/static/subdir/.htpasswd
/testbed/tests/roots/test-html_assets/subdir/_build/index.html
/testbed/tests/roots/test-html_assets/subdir/background.png
/testbed/tests/roots/test-html_entity/conf.py
/testbed/tests/roots/test-html_entity/index.rst
/testbed/tests/roots/test-html_scaled_image_link/conf.py
/testbed/tests/roots/test-html_scaled_image_link/img.png
/testbed/tests/roots/test-html_scaled_image_link/index.rst
/testbed/tests/roots/test-html_style/_static/default.css
/testbed/tests/roots/test-html_style/conf.py
/testbed/tests/roots/test-html_style/index.rst
/testbed/tests/roots/test-image-in-parsed-literal/conf.py
/testbed/tests/roots/test-image-in-parsed-literal/index.rst
/testbed/tests/roots/test-image-in-parsed-literal/pic.png
/testbed/tests/roots/test-image-in-section/conf.py
/testbed/tests/roots/test-image-in-section/index.rst
/testbed/tests/roots/test-image-in-section/pic.png
/testbed/tests/roots/test-images/conf.py
/testbed/tests/roots/test-images/img.gif
/testbed/tests/roots/test-images/img.ja.png
/testbed/tests/roots/test-images/img.pdf
/testbed/tests/roots/test-images/img.png
/testbed/tests/roots/test-images/img.zh.png
/testbed/tests/roots/test-images/index.rst
/testbed/tests/roots/test-images/rimg.png
/testbed/tests/roots/test-images/rimg.png.xx
/testbed/tests/roots/test-images/rimg.xx.png
/testbed/tests/roots/test-images/subdir/index.rst
/testbed/tests/roots/test-images/subdir/rimg.png
/testbed/tests/roots/test-images/subdir/rimg.xx.png
/testbed/tests/roots/test-images/subdir/svgimg.pdf
/testbed/tests/roots/test-images/subdir/svgimg.svg
/testbed/tests/roots/test-images/subdir/svgimg.xx.svg
/testbed/tests/roots/test-images/testimäge.png
/testbed/tests/roots/test-index_on_title/conf.py
/testbed/tests/roots/test-index_on_title/contents.rst
/testbed/tests/roots/test-inheritance/basic_diagram.rst
/testbed/tests/roots/test-inheritance/conf.py
/testbed/tests/roots/test-inheritance/diagram_module_w_2_top_classes.rst
/testbed/tests/roots/test-inheritance/diagram_w_1_top_class.rst
/testbed/tests/roots/test-inheritance/diagram_w_2_top_classes.rst
/testbed/tests/roots/test-inheritance/diagram_w_nested_classes.rst
/testbed/tests/roots/test-inheritance/diagram_w_parts.rst
/testbed/tests/roots/test-inheritance/dummy/__init__.py
/testbed/tests/roots/test-inheritance/dummy/test.py
/testbed/tests/roots/test-inheritance/dummy/test_nested.py
/testbed/tests/roots/test-inheritance/index.rst
/testbed/tests/roots/test-intl/_templates/contents.html
/testbed/tests/roots/test-intl/admonitions.txt
/testbed/tests/roots/test-intl/bom.txt
/testbed/tests/roots/test-intl/conf.py
/testbed/tests/roots/test-intl/definition_terms.txt
/testbed/tests/roots/test-intl/docfields.txt
/testbed/tests/roots/test-intl/external_links.txt
/testbed/tests/roots/test-intl/figure.txt
/testbed/tests/roots/test-intl/footnote.txt
/testbed/tests/roots/test-intl/glossary_terms.txt
/testbed/tests/roots/test-intl/glossary_terms_inconsistency.txt
/testbed/tests/roots/test-intl/i18n.png
/testbed/tests/roots/test-intl/img.png
/testbed/tests/roots/test-intl/index.txt
/testbed/tests/roots/test-intl/index_entries.txt
/testbed/tests/roots/test-intl/label_target.txt
/testbed/tests/roots/test-intl/literalblock.txt
/testbed/tests/roots/test-intl/only.txt
/testbed/tests/roots/test-intl/raw.txt
/testbed/tests/roots/test-intl/refs.txt
/testbed/tests/roots/test-intl/refs_inconsistency.txt
/testbed/tests/roots/test-intl/refs_python_domain.txt
/testbed/tests/roots/test-intl/role_xref.txt
/testbed/tests/roots/test-intl/rubric.txt
/testbed/tests/roots/test-intl/section.txt
/testbed/tests/roots/test-intl/seealso.txt
/testbed/tests/roots/test-intl/subdir/index.txt
/testbed/tests/roots/test-intl/table.txt
/testbed/tests/roots/test-intl/toctree.txt
/testbed/tests/roots/test-intl/topic.txt
/testbed/tests/roots/test-intl/versionchange.txt
/testbed/tests/roots/test-intl/warnings.txt
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/admonitions.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/bom.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/definition_terms.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/docfields.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/external_links.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/figure.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/footnote.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/glossary_terms.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/glossary_terms_inconsistency.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/index.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/index_entries.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/label_target.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/literalblock.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/only.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/raw.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/refs.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/refs_inconsistency.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/refs_python_domain.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/role_xref.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/rubric.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/section.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/seealso.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/sphinx.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/table.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/toctree.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/topic.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/versionchange.po
/testbed/tests/roots/test-intl/xx/LC_MESSAGES/warnings.po
/testbed/tests/roots/test-keep_warnings/conf.py
/testbed/tests/roots/test-keep_warnings/index.rst
/testbed/tests/roots/test-latex-babel/bar.rst
/testbed/tests/roots/test-latex-babel/conf.py
/testbed/tests/roots/test-latex-babel/foo.rst
/testbed/tests/roots/test-latex-babel/index.rst
/testbed/tests/roots/test-latex-equations/conf.py
/testbed/tests/roots/test-latex-equations/equations.rst
/testbed/tests/roots/test-latex-equations/expects/latex-equations.tex
/testbed/tests/roots/test-latex-figure-in-admonition/conf.py
/testbed/tests/roots/test-latex-figure-in-admonition/img.png
/testbed/tests/roots/test-latex-figure-in-admonition/index.rst
/testbed/tests/roots/test-latex-includegraphics/conf.py
/testbed/tests/roots/test-latex-includegraphics/img.png
/testbed/tests/roots/test-latex-includegraphics/index.rst
/testbed/tests/roots/test-latex-includegraphics/sphinx.png
/testbed/tests/roots/test-latex-includegraphics/tall.png
/testbed/tests/roots/test-latex-index/conf.py
/testbed/tests/roots/test-latex-index/index.rst
/testbed/tests/roots/test-latex-labels/conf.py
/testbed/tests/roots/test-latex-labels/index.rst
/testbed/tests/roots/test-latex-labels/otherdoc.rst
/testbed/tests/roots/test-latex-numfig/conf.py
/testbed/tests/roots/test-latex-numfig/index.rst
/testbed/tests/roots/test-latex-numfig/indexhowto.rst
/testbed/tests/roots/test-latex-numfig/indexmanual.rst
/testbed/tests/roots/test-latex-table/_mytemplates/latex/longtable.tex_t
/testbed/tests/roots/test-latex-table/complex.rst
/testbed/tests/roots/test-latex-table/conf.py
/testbed/tests/roots/test-latex-table/expects/complex_spanning_cell.tex
/testbed/tests/roots/test-latex-table/expects/gridtable.tex
/testbed/tests/roots/test-latex-table/expects/longtable.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_align.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_caption.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_stub_columns_and_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_verbatim.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_widths.tex
/testbed/tests/roots/test-latex-table/expects/longtable_having_widths_and_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/longtable_with_tabularcolumn.tex
/testbed/tests/roots/test-latex-table/expects/simple_table.tex
/testbed/tests/roots/test-latex-table/expects/table_having_caption.tex
/testbed/tests/roots/test-latex-table/expects/table_having_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/table_having_stub_columns_and_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/table_having_threeparagraphs_cell_in_first_col.tex
/testbed/tests/roots/test-latex-table/expects/table_having_verbatim.tex
/testbed/tests/roots/test-latex-table/expects/table_having_widths.tex
/testbed/tests/roots/test-latex-table/expects/table_having_widths_and_problematic_cell.tex
/testbed/tests/roots/test-latex-table/expects/tabular_having_widths.tex
/testbed/tests/roots/test-latex-table/expects/tabularcolumn.tex
/testbed/tests/roots/test-latex-table/expects/tabulary_having_widths.tex
/testbed/tests/roots/test-latex-table/index.rst
/testbed/tests/roots/test-latex-table/longtable.rst
/testbed/tests/roots/test-latex-table/tabular.rst
/testbed/tests/roots/test-latex-theme/conf.py
/testbed/tests/roots/test-latex-theme/index.rst
/testbed/tests/roots/test-latex-theme/theme/custom/theme.conf
/testbed/tests/roots/test-latex-title/conf.py
/testbed/tests/roots/test-latex-title/index.rst
/testbed/tests/roots/test-latex-unicode/conf.py
/testbed/tests/roots/test-latex-unicode/index.rst
/testbed/tests/roots/test-linkcheck-localserver-anchor/conf.py
/testbed/tests/roots/test-linkcheck-localserver-anchor/index.rst
/testbed/tests/roots/test-linkcheck-localserver-https/conf.py
/testbed/tests/roots/test-linkcheck-localserver-https/index.rst
/testbed/tests/roots/test-linkcheck-localserver/conf.py
/testbed/tests/roots/test-linkcheck-localserver/index.rst
/testbed/tests/roots/test-linkcheck/conf.py
/testbed/tests/roots/test-linkcheck/links.txt
/testbed/tests/roots/test-locale/locale1/en/LC_MESSAGES/myext.mo
/testbed/tests/roots/test-locale/locale1/en/LC_MESSAGES/myext.po
/testbed/tests/roots/test-locale/locale2/en/LC_MESSAGES/myext.mo
/testbed/tests/roots/test-locale/locale2/en/LC_MESSAGES/myext.po
/testbed/tests/roots/test-manpage_url/conf.py
/testbed/tests/roots/test-manpage_url/index.rst
/testbed/tests/roots/test-markup-citation/conf.py
/testbed/tests/roots/test-markup-citation/index.rst
/testbed/tests/roots/test-markup-rubric/conf.py
/testbed/tests/roots/test-markup-rubric/index.rst
/testbed/tests/roots/test-maxlistdepth/conf.py
/testbed/tests/roots/test-maxlistdepth/index.rst
/testbed/tests/roots/test-metadata/conf.py
/testbed/tests/roots/test-metadata/index.rst
/testbed/tests/roots/test-need-escaped/bar.rst
/testbed/tests/roots/test-need-escaped/baz.rst
/testbed/tests/roots/test-need-escaped/conf.py
/testbed/tests/roots/test-need-escaped/foo.rst
/testbed/tests/roots/test-need-escaped/index.rst
/testbed/tests/roots/test-need-escaped/quux.rst
/testbed/tests/roots/test-need-escaped/qux.rst
/testbed/tests/roots/test-nested-enumerated-list/conf.py
/testbed/tests/roots/test-nested-enumerated-list/index.rst
/testbed/tests/roots/test-nested-tables/conf.py
/testbed/tests/roots/test-nested-tables/index.rst
/testbed/tests/roots/test-numbered-circular/conf.py
/testbed/tests/roots/test-numbered-circular/index.rst
/testbed/tests/roots/test-numbered-circular/sub.rst
/testbed/tests/roots/test-numfig/bar.rst
/testbed/tests/roots/test-numfig/baz.rst
/testbed/tests/roots/test-numfig/conf.py
/testbed/tests/roots/test-numfig/foo.rst
/testbed/tests/roots/test-numfig/index.rst
/testbed/tests/roots/test-numfig/rimg.png
/testbed/tests/roots/test-productionlist/Bare.rst
/testbed/tests/roots/test-productionlist/Dup1.rst
/testbed/tests/roots/test-productionlist/Dup2.rst
/testbed/tests/roots/test-productionlist/LineContinuation.rst
/testbed/tests/roots/test-productionlist/P1.rst
/testbed/tests/roots/test-productionlist/P2.rst
/testbed/tests/roots/test-productionlist/conf.py
/testbed/tests/roots/test-productionlist/firstLineRule.rst
/testbed/tests/roots/test-productionlist/index.rst
/testbed/tests/roots/test-prolog/conf.py
/testbed/tests/roots/test-prolog/index.rst
/testbed/tests/roots/test-prolog/markdown.md
/testbed/tests/roots/test-prolog/prolog_markdown_parser.py
/testbed/tests/roots/test-prolog/restructuredtext.rst
/testbed/tests/roots/test-pycode-egg/conf.py
/testbed/tests/roots/test-pycode-egg/index.rst
/testbed/tests/roots/test-pycode-egg/sample-0.0.0-py3.7.egg
/testbed/tests/roots/test-pycode-egg/src/sample.py
/testbed/tests/roots/test-pycode-egg/src/setup.py
/testbed/tests/roots/test-pycode/cp_1251_coded.py
/testbed/tests/roots/test-reST-code-block/conf.py
/testbed/tests/roots/test-reST-code-block/index.rst
/testbed/tests/roots/test-refonly_bullet_list/conf.py
/testbed/tests/roots/test-refonly_bullet_list/index.rst
/testbed/tests/roots/test-roles-download/another/dummy.dat
/testbed/tests/roots/test-roles-download/conf.py
/testbed/tests/roots/test-roles-download/dummy.dat
/testbed/tests/roots/test-roles-download/index.rst
/testbed/tests/roots/test-root/Makefile
/testbed/tests/roots/test-root/_templates/contentssb.html
/testbed/tests/roots/test-root/_templates/customsb.html
/testbed/tests/roots/test-root/_templates/layout.html
/testbed/tests/roots/test-root/autodoc.txt
/testbed/tests/roots/test-root/autodoc_target.py
/testbed/tests/roots/test-root/bom.txt
/testbed/tests/roots/test-root/conf.py
/testbed/tests/roots/test-root/extapi.txt
/testbed/tests/roots/test-root/extensions.txt
/testbed/tests/roots/test-root/footnote.txt
/testbed/tests/roots/test-root/images.txt
/testbed/tests/roots/test-root/img.foo.png
/testbed/tests/roots/test-root/img.gif
/testbed/tests/roots/test-root/img.pdf
/testbed/tests/roots/test-root/img.png
/testbed/tests/roots/test-root/includes.txt
/testbed/tests/roots/test-root/index.txt
/testbed/tests/roots/test-root/lists.txt
/testbed/tests/roots/test-root/literal.inc
/testbed/tests/roots/test-root/literal_orig.inc
/testbed/tests/roots/test-root/markup.txt
/testbed/tests/roots/test-root/math.txt
/testbed/tests/roots/test-root/objects.txt
/testbed/tests/roots/test-root/otherext.foo
/testbed/tests/roots/test-root/parsermod.py
/testbed/tests/roots/test-root/quotes.inc
/testbed/tests/roots/test-root/rimg.png
/testbed/tests/roots/test-root/special/api.h
/testbed/tests/roots/test-root/special/code.py
/testbed/tests/roots/test-root/subdir/excluded.txt
/testbed/tests/roots/test-root/subdir/images.txt
/testbed/tests/roots/test-root/subdir/img.png
/testbed/tests/roots/test-root/subdir/include.inc
/testbed/tests/roots/test-root/subdir/includes.txt
/testbed/tests/roots/test-root/subdir/simg.png
/testbed/tests/roots/test-root/svgimg.pdf
/testbed/tests/roots/test-root/svgimg.svg
/testbed/tests/roots/test-root/tabs.inc
/testbed/tests/roots/test-root/test.inc
/testbed/tests/roots/test-root/wrongenc.inc
/testbed/tests/roots/test-search/conf.py
/testbed/tests/roots/test-search/index.rst
/testbed/tests/roots/test-search/nosearch.rst
/testbed/tests/roots/test-search/tocitem.rst
/testbed/tests/roots/test-setup/doc/conf.py
/testbed/tests/roots/test-setup/doc/index.txt
/testbed/tests/roots/test-setup/setup.cfg
/testbed/tests/roots/test-setup/setup.py
/testbed/tests/roots/test-smartquotes/conf.py
/testbed/tests/roots/test-smartquotes/index.rst
/testbed/tests/roots/test-stylesheets/_templates/layout.html
/testbed/tests/roots/test-stylesheets/conf.py
/testbed/tests/roots/test-stylesheets/index.rst
/testbed/tests/roots/test-templating/_templates/autosummary/class.rst
/testbed/tests/roots/test-templating/_templates/layout.html
/testbed/tests/roots/test-templating/autosummary_templating.txt
/testbed/tests/roots/test-templating/conf.py
/testbed/tests/roots/test-templating/index.txt
/testbed/tests/roots/test-theming/MANIFEST.in
/testbed/tests/roots/test-theming/child.zip
/testbed/tests/roots/test-theming/conf.py
/testbed/tests/roots/test-theming/index.rst
/testbed/tests/roots/test-theming/parent.zip
/testbed/tests/roots/test-theming/setup.py
/testbed/tests/roots/test-theming/test_theme/__init__.py
/testbed/tests/roots/test-theming/test_theme/staticfiles/layout.html
/testbed/tests/roots/test-theming/test_theme/staticfiles/static/staticimg.png
/testbed/tests/roots/test-theming/test_theme/staticfiles/static/statictmpl.html_t
/testbed/tests/roots/test-theming/test_theme/staticfiles/theme.conf
/testbed/tests/roots/test-theming/test_theme/test-theme/theme.conf
/testbed/tests/roots/test-theming/ziptheme.zip
/testbed/tests/roots/test-tocdepth/bar.rst
/testbed/tests/roots/test-tocdepth/baz.rst
/testbed/tests/roots/test-tocdepth/conf.py
/testbed/tests/roots/test-tocdepth/foo.rst
/testbed/tests/roots/test-tocdepth/index.rst
/testbed/tests/roots/test-toctree-duplicated/conf.py
/testbed/tests/roots/test-toctree-duplicated/foo.rst
/testbed/tests/roots/test-toctree-duplicated/index.rst
/testbed/tests/roots/test-toctree-empty/_templates/localtoc.html
/testbed/tests/roots/test-toctree-empty/conf.py
/testbed/tests/roots/test-toctree-empty/index.rst
/testbed/tests/roots/test-toctree-glob/bar/bar_1.rst
/testbed/tests/roots/test-toctree-glob/bar/bar_2.rst
/testbed/tests/roots/test-toctree-glob/bar/bar_3.rst
/testbed/tests/roots/test-toctree-glob/bar/bar_4/index.rst
/testbed/tests/roots/test-toctree-glob/bar/index.rst
/testbed/tests/roots/test-toctree-glob/baz.rst
/testbed/tests/roots/test-toctree-glob/conf.py
/testbed/tests/roots/test-toctree-glob/foo.rst
/testbed/tests/roots/test-toctree-glob/index.rst
/testbed/tests/roots/test-toctree-glob/quux.rst
/testbed/tests/roots/test-toctree-glob/qux/index.rst
/testbed/tests/roots/test-toctree-glob/qux/qux_1.rst
/testbed/tests/roots/test-toctree-glob/qux/qux_2.rst
/testbed/tests/roots/test-toctree-maxdepth/bar.rst
/testbed/tests/roots/test-toctree-maxdepth/baz.rst
/testbed/tests/roots/test-toctree-maxdepth/conf.py
/testbed/tests/roots/test-toctree-maxdepth/foo.rst
/testbed/tests/roots/test-toctree-maxdepth/index.rst
/testbed/tests/roots/test-toctree-maxdepth/qux.rst
/testbed/tests/roots/test-toctree/bar.rst
/testbed/tests/roots/test-toctree/baz.rst
/testbed/tests/roots/test-toctree/conf.py
/testbed/tests/roots/test-toctree/foo.rst
/testbed/tests/roots/test-toctree/index.rst
/testbed/tests/roots/test-toctree/quux.rst
/testbed/tests/roots/test-toctree/qux.rst
/testbed/tests/roots/test-toctree/tocdepth.rst
/testbed/tests/roots/test-trim_doctest_flags/conf.py
/testbed/tests/roots/test-trim_doctest_flags/index.rst
/testbed/tests/roots/test-versioning/added.txt
/testbed/tests/roots/test-versioning/conf.py
/testbed/tests/roots/test-versioning/deleted.txt
/testbed/tests/roots/test-versioning/deleted_end.txt
/testbed/tests/roots/test-versioning/index.txt
/testbed/tests/roots/test-versioning/insert.txt
/testbed/tests/roots/test-versioning/insert_beginning.txt
/testbed/tests/roots/test-versioning/insert_similar.txt
/testbed/tests/roots/test-versioning/modified.txt
/testbed/tests/roots/test-versioning/original.txt
/testbed/tests/roots/test-warnings/autodoc_fodder.py
/testbed/tests/roots/test-warnings/conf.py
/testbed/tests/roots/test-warnings/index.rst
/testbed/tests/roots/test-warnings/svgimg.pdf
/testbed/tests/roots/test-warnings/svgimg.svg
/testbed/tests/roots/test-warnings/undecodable.rst
/testbed/tests/roots/test-warnings/wrongenc.inc
/testbed/tests/test_api_translator.py
/testbed/tests/test_application.py
/testbed/tests/test_build.py
/testbed/tests/test_build_changes.py
/testbed/tests/test_build_dirhtml.py
/testbed/tests/test_build_epub.py
/testbed/tests/test_build_gettext.py
/testbed/tests/test_build_html.py
/testbed/tests/test_build_latex.py
/testbed/tests/test_build_linkcheck.py
/testbed/tests/test_build_manpage.py
/testbed/tests/test_build_texinfo.py
/testbed/tests/test_build_text.py
/testbed/tests/test_builder.py
/testbed/tests/test_catalogs.py
/testbed/tests/test_config.py
/testbed/tests/test_correct_year.py
/testbed/tests/test_directive_code.py
/testbed/tests/test_directive_only.py
/testbed/tests/test_directive_other.py
/testbed/tests/test_directive_patch.py
/testbed/tests/test_docutilsconf.py
/testbed/tests/test_domain_c.py
/testbed/tests/test_domain_cpp.py
/testbed/tests/test_domain_js.py
/testbed/tests/test_domain_py.py
/testbed/tests/test_domain_rst.py
/testbed/tests/test_domain_std.py
/testbed/tests/test_environment.py
/testbed/tests/test_environment_indexentries.py
/testbed/tests/test_environment_toctree.py
/testbed/tests/test_errors.py
/testbed/tests/test_events.py
/testbed/tests/test_ext_apidoc.py
/testbed/tests/test_ext_autodoc.py
/testbed/tests/test_ext_autodoc_autoattribute.py
/testbed/tests/test_ext_autodoc_autoclass.py
/testbed/tests/test_ext_autodoc_autodata.py
/testbed/tests/test_ext_autodoc_autofunction.py
/testbed/tests/test_ext_autodoc_automodule.py
/testbed/tests/test_ext_autodoc_configs.py
/testbed/tests/test_ext_autodoc_events.py
/testbed/tests/test_ext_autodoc_mock.py
/testbed/tests/test_ext_autodoc_private_members.py
/testbed/tests/test_ext_autosectionlabel.py
/testbed/tests/test_ext_autosummary.py
/testbed/tests/test_ext_coverage.py
/testbed/tests/test_ext_doctest.py
/testbed/tests/test_ext_duration.py
/testbed/tests/test_ext_githubpages.py
/testbed/tests/test_ext_graphviz.py
/testbed/tests/test_ext_ifconfig.py
/testbed/tests/test_ext_imgconverter.py
/testbed/tests/test_ext_inheritance_diagram.py
/testbed/tests/test_ext_intersphinx.py
/testbed/tests/test_ext_math.py
/testbed/tests/test_ext_napoleon.py
/testbed/tests/test_ext_napoleon_docstring.py
/testbed/tests/test_ext_napoleon_iterators.py
/testbed/tests/test_ext_todo.py
/testbed/tests/test_ext_viewcode.py
/testbed/tests/test_highlighting.py
/testbed/tests/test_intl.py
/testbed/tests/test_locale.py
/testbed/tests/test_markup.py
/testbed/tests/test_metadata.py
/testbed/tests/test_parser.py
/testbed/tests/test_project.py
/testbed/tests/test_pycode.py
/testbed/tests/test_pycode_ast.py
/testbed/tests/test_pycode_parser.py
/testbed/tests/test_quickstart.py
/testbed/tests/test_roles.py
/testbed/tests/test_search.py
/testbed/tests/test_setup_command.py
/testbed/tests/test_smartquotes.py
/testbed/tests/test_templating.py
/testbed/tests/test_theming.py
/testbed/tests/test_toctree.py
/testbed/tests/test_transforms_post_transforms_code.py
/testbed/tests/test_util.py
/testbed/tests/test_util_docstrings.py
/testbed/tests/test_util_docutils.py
/testbed/tests/test_util_fileutil.py
/testbed/tests/test_util_i18n.py
/testbed/tests/test_util_images.py
/testbed/tests/test_util_inspect.py
/testbed/tests/test_util_inventory.py
/testbed/tests/test_util_jsdump.py
/testbed/tests/test_util_logging.py
/testbed/tests/test_util_matching.py
/testbed/tests/test_util_nodes.py
/testbed/tests/test_util_pycompat.py
/testbed/tests/test_util_rst.py
/testbed/tests/test_util_template.py
/testbed/tests/test_util_typing.py
/testbed/tests/test_versioning.py
/testbed/tests/test_writer_latex.py
/testbed/tests/typing_test_data.py
/testbed/tests/utils.py
/testbed/tox.ini
/testbed/utils/CHANGES_template
/testbed/utils/__init__.py
/testbed/utils/bump_docker.sh
/testbed/utils/bump_version.py
/testbed/utils/checks.py
/testbed/utils/doclinter.py
/testbed/utils/jssplitter_generator.py
/testbed/utils/release-checklist
```

---

## STEP 3

### RESPONSE
```
Now, let's look at the PR description more closely. The issue is about the `viewcode` extension creating pages for epub even when `viewcode_enable_epub=False` is set. Let's examine the viewcode extension file:
```

### ACTION
```
str_replace_editor view /testbed/sphinx/ext/viewcode.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sphinx/ext/viewcode.py:
     1	"""
     2	    sphinx.ext.viewcode
     3	    ~~~~~~~~~~~~~~~~~~~
     4	
     5	    Add links to module code in Python object descriptions.
     6	
     7	    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
     8	    :license: BSD, see LICENSE for details.
     9	"""
    10	
    11	import posixpath
    12	import traceback
    13	from os import path
    14	from typing import Any, Dict, Generator, Iterable, Optional, Set, Tuple, cast
    15	
    16	from docutils import nodes
    17	from docutils.nodes import Element, Node
    18	
    19	import sphinx
    20	from sphinx import addnodes
    21	from sphinx.application import Sphinx
    22	from sphinx.builders.html import StandaloneHTMLBuilder
    23	from sphinx.environment import BuildEnvironment
    24	from sphinx.locale import _, __
    25	from sphinx.pycode import ModuleAnalyzer
    26	from sphinx.util import get_full_modname, logging, status_iterator
    27	from sphinx.util.nodes import make_refnode
    28	
    29	logger = logging.getLogger(__name__)
    30	
    31	
    32	OUTPUT_DIRNAME = '_modules'
    33	
    34	
    35	def _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]:
    36	    try:
    37	        return get_full_modname(modname, attribute)
    38	    except AttributeError:
    39	        # sphinx.ext.viewcode can't follow class instance attribute
    40	        # then AttributeError logging output only verbose mode.
    41	        logger.verbose('Didn\'t find %s in %s', attribute, modname)
    42	        return None
    43	    except Exception as e:
    44	        # sphinx.ext.viewcode follow python domain directives.
    45	        # because of that, if there are no real modules exists that specified
    46	        # by py:function or other directives, viewcode emits a lot of warnings.
    47	        # It should be displayed only verbose mode.
    48	        logger.verbose(traceback.format_exc().rstrip())
    49	        logger.verbose('viewcode can\'t import %s, failed with error "%s"', modname, e)
    50	        return None
    51	
    52	
    53	def doctree_read(app: Sphinx, doctree: Node) -> None:
    54	    env = app.builder.env
    55	    if not hasattr(env, '_viewcode_modules'):
    56	        env._viewcode_modules = {}  # type: ignore
    57	    if app.builder.name == "singlehtml":
    58	        return
    59	    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
    60	        return
    61	
    62	    def has_tag(modname: str, fullname: str, docname: str, refname: str) -> bool:
    63	        entry = env._viewcode_modules.get(modname, None)  # type: ignore
    64	        if entry is False:
    65	            return False
    66	
    67	        code_tags = app.emit_firstresult('viewcode-find-source', modname)
    68	        if code_tags is None:
    69	            try:
    70	                analyzer = ModuleAnalyzer.for_module(modname)
    71	                analyzer.find_tags()
    72	            except Exception:
    73	                env._viewcode_modules[modname] = False  # type: ignore
    74	                return False
    75	
    76	            code = analyzer.code
    77	            tags = analyzer.tags
    78	        else:
    79	            code, tags = code_tags
    80	
    81	        if entry is None or entry[0] != code:
    82	            entry = code, tags, {}, refname
    83	            env._viewcode_modules[modname] = entry  # type: ignore
    84	        _, tags, used, _ = entry
    85	        if fullname in tags:
    86	            used[fullname] = docname
    87	            return True
    88	
    89	        return False
    90	
    91	    for objnode in doctree.traverse(addnodes.desc):
    92	        if objnode.get('domain') != 'py':
    93	            continue
    94	        names = set()  # type: Set[str]
    95	        for signode in objnode:
    96	            if not isinstance(signode, addnodes.desc_signature):
    97	                continue
    98	            modname = signode.get('module')
    99	            fullname = signode.get('fullname')
   100	            refname = modname
   101	            if env.config.viewcode_follow_imported_members:
   102	                new_modname = app.emit_firstresult(
   103	                    'viewcode-follow-imported', modname, fullname,
   104	                )
   105	                if not new_modname:
   106	                    new_modname = _get_full_modname(app, modname, fullname)
   107	                modname = new_modname
   108	            if not modname:
   109	                continue
   110	            fullname = signode.get('fullname')
   111	            if not has_tag(modname, fullname, env.docname, refname):
   112	                continue
   113	            if fullname in names:
   114	                # only one link per name, please
   115	                continue
   116	            names.add(fullname)
   117	            pagename = posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))
   118	            inline = nodes.inline('', _('[source]'), classes=['viewcode-link'])
   119	            onlynode = addnodes.only(expr='html')
   120	            onlynode += addnodes.pending_xref('', inline, reftype='viewcode', refdomain='std',
   121	                                              refexplicit=False, reftarget=pagename,
   122	                                              refid=fullname, refdoc=env.docname)
   123	            signode += onlynode
   124	
   125	
   126	def env_merge_info(app: Sphinx, env: BuildEnvironment, docnames: Iterable[str],
   127	                   other: BuildEnvironment) -> None:
   128	    if not hasattr(other, '_viewcode_modules'):
   129	        return
   130	    # create a _viewcode_modules dict on the main environment
   131	    if not hasattr(env, '_viewcode_modules'):
   132	        env._viewcode_modules = {}  # type: ignore
   133	    # now merge in the information from the subprocess
   134	    env._viewcode_modules.update(other._viewcode_modules)  # type: ignore
   135	
   136	
   137	def missing_reference(app: Sphinx, env: BuildEnvironment, node: Element, contnode: Node
   138	                      ) -> Optional[Node]:
   139	    # resolve our "viewcode" reference nodes -- they need special treatment
   140	    if node['reftype'] == 'viewcode':
   141	        return make_refnode(app.builder, node['refdoc'], node['reftarget'],
   142	                            node['refid'], contnode)
   143	
   144	    return None
   145	
   146	
   147	def get_module_filename(app: Sphinx, modname: str) -> Optional[str]:
   148	    """Get module filename for *modname*."""
   149	    source_info = app.emit_firstresult('viewcode-find-source', modname)
   150	    if source_info:
   151	        return None
   152	    else:
   153	        try:
   154	            filename, source = ModuleAnalyzer.get_module_source(modname)
   155	            return filename
   156	        except Exception:
   157	            return None
   158	
   159	
   160	def should_generate_module_page(app: Sphinx, modname: str) -> bool:
   161	    """Check generation of module page is needed."""
   162	    module_filename = get_module_filename(app, modname)
   163	    if module_filename is None:
   164	        # Always (re-)generate module page when module filename is not found.
   165	        return True
   166	
   167	    builder = cast(StandaloneHTMLBuilder, app.builder)
   168	    basename = modname.replace('.', '/') + builder.out_suffix
   169	    page_filename = path.join(app.outdir, '_modules/', basename)
   170	
   171	    try:
   172	        if path.getmtime(module_filename) <= path.getmtime(page_filename):
   173	            # generation is not needed if the HTML page is newer than module file.
   174	            return False
   175	    except IOError:
   176	        pass
   177	
   178	    return True
   179	
   180	
   181	def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
   182	    env = app.builder.env
   183	    if not hasattr(env, '_viewcode_modules'):
   184	        return
   185	    highlighter = app.builder.highlighter  # type: ignore
   186	    urito = app.builder.get_relative_uri
   187	
   188	    modnames = set(env._viewcode_modules)  # type: ignore
   189	
   190	    for modname, entry in status_iterator(
   191	            sorted(env._viewcode_modules.items()),  # type: ignore
   192	            __('highlighting module code... '), "blue",
   193	            len(env._viewcode_modules),  # type: ignore
   194	            app.verbosity, lambda x: x[0]):
   195	        if not entry:
   196	            continue
   197	        if not should_generate_module_page(app, modname):
   198	            continue
   199	
   200	        code, tags, used, refname = entry
   201	        # construct a page name for the highlighted source
   202	        pagename = posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))
   203	        # highlight the source using the builder's highlighter
   204	        if env.config.highlight_language in ('python3', 'default', 'none'):
   205	            lexer = env.config.highlight_language
   206	        else:
   207	            lexer = 'python'
   208	        highlighted = highlighter.highlight_block(code, lexer, linenos=False)
   209	        # split the code into lines
   210	        lines = highlighted.splitlines()
   211	        # split off wrap markup from the first line of the actual code
   212	        before, after = lines[0].split('<pre>')
   213	        lines[0:1] = [before + '<pre>', after]
   214	        # nothing to do for the last line; it always starts with </pre> anyway
   215	        # now that we have code lines (starting at index 1), insert anchors for
   216	        # the collected tags (HACK: this only works if the tag boundaries are
   217	        # properly nested!)
   218	        maxindex = len(lines) - 1
   219	        for name, docname in used.items():
   220	            type, start, end = tags[name]
   221	            backlink = urito(pagename, docname) + '#' + refname + '.' + name
   222	            lines[start] = (
   223	                '<div class="viewcode-block" id="%s"><a class="viewcode-back" '
   224	                'href="%s">%s</a>' % (name, backlink, _('[docs]')) +
   225	                lines[start])
   226	            lines[min(end, maxindex)] += '</div>'
   227	        # try to find parents (for submodules)
   228	        parents = []
   229	        parent = modname
   230	        while '.' in parent:
   231	            parent = parent.rsplit('.', 1)[0]
   232	            if parent in modnames:
   233	                parents.append({
   234	                    'link': urito(pagename,
   235	                                  posixpath.join(OUTPUT_DIRNAME, parent.replace('.', '/'))),
   236	                    'title': parent})
   237	        parents.append({'link': urito(pagename, posixpath.join(OUTPUT_DIRNAME, 'index')),
   238	                        'title': _('Module code')})
   239	        parents.reverse()
   240	        # putting it all together
   241	        context = {
   242	            'parents': parents,
   243	            'title': modname,
   244	            'body': (_('<h1>Source code for %s</h1>') % modname +
   245	                     '\n'.join(lines)),
   246	        }
   247	        yield (pagename, context, 'page.html')
   248	
   249	    if not modnames:
   250	        return
   251	
   252	    html = ['\n']
   253	    # the stack logic is needed for using nested lists for submodules
   254	    stack = ['']
   255	    for modname in sorted(modnames):
   256	        if modname.startswith(stack[-1]):
   257	            stack.append(modname + '.')
   258	            html.append('<ul>')
   259	        else:
   260	            stack.pop()
   261	            while not modname.startswith(stack[-1]):
   262	                stack.pop()
   263	                html.append('</ul>')
   264	            stack.append(modname + '.')
   265	        html.append('<li><a href="%s">%s</a></li>\n' % (
   266	            urito(posixpath.join(OUTPUT_DIRNAME, 'index'),
   267	                  posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))),
   268	            modname))
   269	    html.append('</ul>' * (len(stack) - 1))
   270	    context = {
   271	        'title': _('Overview: module code'),
   272	        'body': (_('<h1>All modules for which code is available</h1>') +
   273	                 ''.join(html)),
   274	    }
   275	
   276	    yield (posixpath.join(OUTPUT_DIRNAME, 'index'), context, 'page.html')
   277	
   278	
   279	def setup(app: Sphinx) -> Dict[str, Any]:
   280	    app.add_config_value('viewcode_import', None, False)
   281	    app.add_config_value('viewcode_enable_epub', False, False)
   282	    app.add_config_value('viewcode_follow_imported_members', True, False)
   283	    app.connect('doctree-read', doctree_read)
   284	    app.connect('env-merge-info', env_merge_info)
   285	    app.connect('html-collect-pages', collect_pages)
   286	    app.connect('missing-reference', missing_reference)
   287	    # app.add_config_value('viewcode_include_modules', [], 'env')
   288	    # app.add_config_value('viewcode_exclude_modules', [], 'env')
   289	    app.add_event('viewcode-find-source')
   290	    app.add_event('viewcode-follow-imported')
   291	    return {
   292	        'version': sphinx.__display_version__,
   293	        'env_version': 1,
   294	        'parallel_read_safe': True
   295	    }
   296
```

---

## STEP 4

### RESPONSE
```
Let's also look at the epub builder to understand how it works:
```

### ACTION
```
str_replace_editor view /testbed/sphinx/builders/epub3.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sphinx/builders/epub3.py:
     1	"""
     2	    sphinx.builders.epub3
     3	    ~~~~~~~~~~~~~~~~~~~~~
     4	
     5	    Build epub3 files.
     6	    Originally derived from epub.py.
     7	
     8	    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
     9	    :license: BSD, see LICENSE for details.
    10	"""
    11	
    12	import html
    13	import warnings
    14	from collections import namedtuple
    15	from os import path
    16	from typing import Any, Dict, List, Set, Tuple
    17	
    18	from sphinx import package_dir
    19	from sphinx.application import Sphinx
    20	from sphinx.builders import _epub_base
    21	from sphinx.config import ENUM, Config
    22	from sphinx.deprecation import RemovedInSphinx40Warning
    23	from sphinx.locale import __
    24	from sphinx.util import logging, xmlname_checker
    25	from sphinx.util.fileutil import copy_asset_file
    26	from sphinx.util.i18n import format_date
    27	from sphinx.util.osutil import make_filename
    28	
    29	logger = logging.getLogger(__name__)
    30	
    31	
    32	NavPoint = namedtuple('NavPoint', ['text', 'refuri', 'children'])
    33	
    34	# writing modes
    35	PAGE_PROGRESSION_DIRECTIONS = {
    36	    'horizontal': 'ltr',
    37	    'vertical': 'rtl',
    38	}
    39	IBOOK_SCROLL_AXIS = {
    40	    'horizontal': 'vertical',
    41	    'vertical': 'horizontal',
    42	}
    43	THEME_WRITING_MODES = {
    44	    'vertical': 'vertical-rl',
    45	    'horizontal': 'horizontal-tb',
    46	}
    47	
    48	DOCTYPE = '''<!DOCTYPE html>'''
    49	
    50	HTML_TAG = (
    51	    '<html xmlns="http://www.w3.org/1999/xhtml" '
    52	    'xmlns:epub="http://www.idpf.org/2007/ops">'
    53	)
    54	
    55	
    56	class Epub3Builder(_epub_base.EpubBuilder):
    57	    """
    58	    Builder that outputs epub3 files.
    59	
    60	    It creates the metainfo files content.opf, nav.xhtml, toc.ncx, mimetype,
    61	    and META-INF/container.xml. Afterwards, all necessary files are zipped to
    62	    an epub file.
    63	    """
    64	    name = 'epub'
    65	    epilog = __('The ePub file is in %(outdir)s.')
    66	
    67	    supported_remote_images = False
    68	    template_dir = path.join(package_dir, 'templates', 'epub3')
    69	    doctype = DOCTYPE
    70	    html_tag = HTML_TAG
    71	    use_meta_charset = True
    72	
    73	    # Finish by building the epub file
    74	    def handle_finish(self) -> None:
    75	        """Create the metainfo files and finally the epub."""
    76	        self.get_toc()
    77	        self.build_mimetype()
    78	        self.build_container()
    79	        self.build_content()
    80	        self.build_navigation_doc()
    81	        self.build_toc()
    82	        self.build_epub()
    83	
    84	    def validate_config_value(self) -> None:
    85	        warnings.warn('Epub3Builder.validate_config_value() is deprecated.',
    86	                      RemovedInSphinx40Warning, stacklevel=2)
    87	
    88	    def content_metadata(self) -> Dict:
    89	        """Create a dictionary with all metadata for the content.opf
    90	        file properly escaped.
    91	        """
    92	        writing_mode = self.config.epub_writing_mode
    93	
    94	        metadata = super().content_metadata()
    95	        metadata['description'] = html.escape(self.config.epub_description)
    96	        metadata['contributor'] = html.escape(self.config.epub_contributor)
    97	        metadata['page_progression_direction'] = PAGE_PROGRESSION_DIRECTIONS.get(writing_mode)
    98	        metadata['ibook_scroll_axis'] = IBOOK_SCROLL_AXIS.get(writing_mode)
    99	        metadata['date'] = html.escape(format_date("%Y-%m-%dT%H:%M:%SZ"))
   100	        metadata['version'] = html.escape(self.config.version)
   101	        metadata['epub_version'] = self.config.epub_version
   102	        return metadata
   103	
   104	    def prepare_writing(self, docnames: Set[str]) -> None:
   105	        super().prepare_writing(docnames)
   106	
   107	        writing_mode = self.config.epub_writing_mode
   108	        self.globalcontext['theme_writing_mode'] = THEME_WRITING_MODES.get(writing_mode)
   109	        self.globalcontext['html_tag'] = self.html_tag
   110	        self.globalcontext['use_meta_charset'] = self.use_meta_charset
   111	        self.globalcontext['skip_ua_compatible'] = True
   112	
   113	    def build_navlist(self, navnodes: List[Dict[str, Any]]) -> List[NavPoint]:
   114	        """Create the toc navigation structure.
   115	
   116	        This method is almost same as build_navpoints method in epub.py.
   117	        This is because the logical navigation structure of epub3 is not
   118	        different from one of epub2.
   119	
   120	        The difference from build_navpoints method is templates which are used
   121	        when generating navigation documents.
   122	        """
   123	        navstack = []  # type: List[NavPoint]
   124	        navstack.append(NavPoint('', '', []))
   125	        level = 0
   126	        for node in navnodes:
   127	            if not node['text']:
   128	                continue
   129	            file = node['refuri'].split('#')[0]
   130	            if file in self.ignored_files:
   131	                continue
   132	            if node['level'] > self.config.epub_tocdepth:
   133	                continue
   134	
   135	            navpoint = NavPoint(node['text'], node['refuri'], [])
   136	            if node['level'] == level:
   137	                navstack.pop()
   138	                navstack[-1].children.append(navpoint)
   139	                navstack.append(navpoint)
   140	            elif node['level'] == level + 1:
   141	                level += 1
   142	                navstack[-1].children.append(navpoint)
   143	                navstack.append(navpoint)
   144	            elif node['level'] < level:
   145	                while node['level'] < len(navstack):
   146	                    navstack.pop()
   147	                level = node['level']
   148	                navstack[-1].children.append(navpoint)
   149	                navstack.append(navpoint)
   150	            else:
   151	                raise RuntimeError('Should never reach here. It might be a bug.')
   152	
   153	        return navstack[0].children
   154	
   155	    def navigation_doc_metadata(self, navlist: List[NavPoint]) -> Dict:
   156	        """Create a dictionary with all metadata for the nav.xhtml file
   157	        properly escaped.
   158	        """
   159	        metadata = {}  # type: Dict
   160	        metadata['lang'] = html.escape(self.config.epub_language)
   161	        metadata['toc_locale'] = html.escape(self.guide_titles['toc'])
   162	        metadata['navlist'] = navlist
   163	        return metadata
   164	
   165	    def build_navigation_doc(self, outdir: str = None, outname: str = 'nav.xhtml') -> None:
   166	        """Write the metainfo file nav.xhtml."""
   167	        if outdir:
   168	            warnings.warn('The arguments of Epub3Builder.build_navigation_doc() '
   169	                          'is deprecated.', RemovedInSphinx40Warning, stacklevel=2)
   170	        else:
   171	            outdir = self.outdir
   172	
   173	        logger.info(__('writing %s file...'), outname)
   174	
   175	        if self.config.epub_tocscope == 'default':
   176	            doctree = self.env.get_and_resolve_doctree(
   177	                self.config.master_doc, self,
   178	                prune_toctrees=False, includehidden=False)
   179	            refnodes = self.get_refnodes(doctree, [])
   180	            self.toc_add_files(refnodes)
   181	        else:
   182	            # 'includehidden'
   183	            refnodes = self.refnodes
   184	        navlist = self.build_navlist(refnodes)
   185	        copy_asset_file(path.join(self.template_dir, 'nav.xhtml_t'),
   186	                        path.join(outdir, outname),
   187	                        self.navigation_doc_metadata(navlist))
   188	
   189	        # Add nav.xhtml to epub file
   190	        if outname not in self.files:
   191	            self.files.append(outname)
   192	
   193	
   194	def validate_config_values(app: Sphinx) -> None:
   195	    if app.builder.name != 'epub':
   196	        return
   197	
   198	    # <package> lang attribute, dc:language
   199	    if not app.config.epub_language:
   200	        logger.warning(__('conf value "epub_language" (or "language") '
   201	                          'should not be empty for EPUB3'))
   202	    # <package> unique-identifier attribute
   203	    if not xmlname_checker().match(app.config.epub_uid):
   204	        logger.warning(__('conf value "epub_uid" should be XML NAME for EPUB3'))
   205	    # dc:title
   206	    if not app.config.epub_title:
   207	        logger.warning(__('conf value "epub_title" (or "html_title") '
   208	                          'should not be empty for EPUB3'))
   209	    # dc:creator
   210	    if not app.config.epub_author:
   211	        logger.warning(__('conf value "epub_author" should not be empty for EPUB3'))
   212	    # dc:contributor
   213	    if not app.config.epub_contributor:
   214	        logger.warning(__('conf value "epub_contributor" should not be empty for EPUB3'))
   215	    # dc:description
   216	    if not app.config.epub_description:
   217	        logger.warning(__('conf value "epub_description" should not be empty for EPUB3'))
   218	    # dc:publisher
   219	    if not app.config.epub_publisher:
   220	        logger.warning(__('conf value "epub_publisher" should not be empty for EPUB3'))
   221	    # dc:rights
   222	    if not app.config.epub_copyright:
   223	        logger.warning(__('conf value "epub_copyright" (or "copyright")'
   224	                          'should not be empty for EPUB3'))
   225	    # dc:identifier
   226	    if not app.config.epub_identifier:
   227	        logger.warning(__('conf value "epub_identifier" should not be empty for EPUB3'))
   228	    # meta ibooks:version
   229	    if not app.config.version:
   230	        logger.warning(__('conf value "version" should not be empty for EPUB3'))
   231	
   232	
   233	def convert_epub_css_files(app: Sphinx, config: Config) -> None:
   234	    """This converts string styled epub_css_files to tuple styled one."""
   235	    epub_css_files = []  # type: List[Tuple[str, Dict]]
   236	    for entry in config.epub_css_files:
   237	        if isinstance(entry, str):
   238	            epub_css_files.append((entry, {}))
   239	        else:
   240	            try:
   241	                filename, attrs = entry
   242	                epub_css_files.append((filename, attrs))
   243	            except Exception:
   244	                logger.warning(__('invalid css_file: %r, ignored'), entry)
   245	                continue
   246	
   247	    config.epub_css_files = epub_css_files  # type: ignore
   248	
   249	
   250	def setup(app: Sphinx) -> Dict[str, Any]:
   251	    app.add_builder(Epub3Builder)
   252	
   253	    # config values
   254	    app.add_config_value('epub_basename', lambda self: make_filename(self.project), None)
   255	    app.add_config_value('epub_version', 3.0, 'epub')  # experimental
   256	    app.add_config_value('epub_theme', 'epub', 'epub')
   257	    app.add_config_value('epub_theme_options', {}, 'epub')
   258	    app.add_config_value('epub_title', lambda self: self.project, 'epub')
   259	    app.add_config_value('epub_author', lambda self: self.author, 'epub')
   260	    app.add_config_value('epub_language', lambda self: self.language or 'en', 'epub')
   261	    app.add_config_value('epub_publisher', lambda self: self.author, 'epub')
   262	    app.add_config_value('epub_copyright', lambda self: self.copyright, 'epub')
   263	    app.add_config_value('epub_identifier', 'unknown', 'epub')
   264	    app.add_config_value('epub_scheme', 'unknown', 'epub')
   265	    app.add_config_value('epub_uid', 'unknown', 'env')
   266	    app.add_config_value('epub_cover', (), 'env')
   267	    app.add_config_value('epub_guide', (), 'env')
   268	    app.add_config_value('epub_pre_files', [], 'env')
   269	    app.add_config_value('epub_post_files', [], 'env')
   270	    app.add_config_value('epub_css_files', lambda config: config.html_css_files, 'epub')
   271	    app.add_config_value('epub_exclude_files', [], 'env')
   272	    app.add_config_value('epub_tocdepth', 3, 'env')
   273	    app.add_config_value('epub_tocdup', True, 'env')
   274	    app.add_config_value('epub_tocscope', 'default', 'env')
   275	    app.add_config_value('epub_fix_images', False, 'env')
   276	    app.add_config_value('epub_max_image_width', 0, 'env')
   277	    app.add_config_value('epub_show_urls', 'inline', 'epub')
   278	    app.add_config_value('epub_use_index', lambda self: self.html_use_index, 'epub')
   279	    app.add_config_value('epub_description', 'unknown', 'epub')
   280	    app.add_config_value('epub_contributor', 'unknown', 'epub')
   281	    app.add_config_value('epub_writing_mode', 'horizontal', 'epub',
   282	                         ENUM('horizontal', 'vertical'))
   283	
   284	    # event handlers
   285	    app.connect('config-inited', convert_epub_css_files, priority=800)
   286	    app.connect('builder-inited', validate_config_values)
   287	
   288	    return {
   289	        'version': 'builtin',
   290	        'parallel_read_safe': True,
   291	        'parallel_write_safe': True,
   292	    }
   293
```

---

## STEP 5

### RESPONSE
```
Let's also check the base epub builder:
```

### ACTION
```
str_replace_editor view /testbed/sphinx/builders/_epub_base.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 """
     2     sphinx.builders._epub_base
     3     ~~~~~~~~~~~~~~~~~~~~~~~~~~
     4 
     5     Base class of epub2/epub3 builders.
     6 
     7     :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
     8     :license: BSD, see LICENSE for details.
     9 """
    10 
    11 import html
    12 import os
    13 import re
    14 import warnings
    15 from collections import namedtuple
    16 from os import path
    17 from typing import Any, Dict, List, Set, Tuple
    18 from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile
    19 
    20 from docutils import nodes
    21 from docutils.nodes import Element, Node
    22 from docutils.utils import smartquotes
    23 
    24 from sphinx import addnodes
    25 from sphinx.builders.html import BuildInfo, StandaloneHTMLBuilder
    26 from sphinx.deprecation import RemovedInSphinx40Warning
    27 from sphinx.locale import __
    28 from sphinx.util import logging, status_iterator
    29 from sphinx.util.fileutil import copy_asset_file
    30 from sphinx.util.i18n import format_date
    31 from sphinx.util.osutil import copyfile, ensuredir
    32 
    33 try:
    34     from PIL import Image
    35 except ImportError:
    36     Image = None
    37 
    38 
    39 logger = logging.getLogger(__name__)
    40 
    41 
    42 # (Fragment) templates from which the metainfo files content.opf and
    43 # toc.ncx are created.
    44 # This template section also defines strings that are embedded in the html
    45 # output but that may be customized by (re-)setting module attributes,
    46 # e.g. from conf.py.
    47 
    48 COVERPAGE_NAME = 'epub-cover.xhtml'
    49 
    50 TOCTREE_TEMPLATE = 'toctree-l%d'
    51 
    52 LINK_TARGET_TEMPLATE = ' [%(uri)s]'
    53 
    54 FOOTNOTE_LABEL_TEMPLATE = '#%d'
    55 
    56 FOOTNOTES_RUBRIC_NAME = 'Footnotes'
    57 
    58 CSS_LINK_TARGET_CLASS = 'link-target'
    59 
    60 # XXX These strings should be localized according to epub_language
    61 GUIDE_TITLES = {
    62     'toc': 'Table of Contents',
    63     'cover': 'Cover'
    64 }
    65 
    66 MEDIA_TYPES = {
    67     '.xhtml': 'application/xhtml+xml',
    68     '.css': 'text/css',
    69     '.png': 'image/png',
    70     '.gif': 'image/gif',
    71     '.svg': 'image/svg+xml',
    72     '.jpg': 'image/jpeg',
    73     '.jpeg': 'image/jpeg',
    74     '.otf': 'application/x-font-otf',
    75     '.ttf': 'application/x-font-ttf',
    76     '.woff': 'application/font-woff',
    77 }
    78 
    79 VECTOR_GRAPHICS_EXTENSIONS = ('.svg',)
    80 
    81 # Regular expression to match colons only in local fragment identifiers.
    82 # If the URI contains a colon before the #,
    83 # it is an external link that should not change.
    84 REFURI_RE = re.compile("([^#:]*#)(.*)")
    85 
    86 
    87 ManifestItem = namedtuple('ManifestItem', ['href', 'id', 'media_type'])
    88 Spine = namedtuple('Spine', ['idref', 'linear'])
    89 Guide = namedtuple('Guide', ['type', 'title', 'uri'])
    90 NavPoint = namedtuple('NavPoint', ['navpoint', 'playorder', 'text', 'refuri', 'children'])
    91 
    92 
    93 def sphinx_smarty_pants(t: str, language: str = 'en') -> str:
    94     t = t.replace('&quot;', '"')
    95     t = smartquotes.educateDashesOldSchool(t)
    96     t = smartquotes.educateQuotes(t, language)
    97     t = t.replace('"', '&quot;')
    98     return t
    99 
   100 
   101 ssp = sphinx_smarty_pants
   102 
   103 
   104 # The epub publisher
   105 
   106 class EpubBuilder(StandaloneHTMLBuilder):
   107     """
   108     Builder that outputs epub files.
   109 
   110     It creates the metainfo files container.opf, toc.ncx, mimetype, and
   111     META-INF/container.xml.  Afterwards, all necessary files are zipped to an
   112     epub file.
   113     """
   114 
   115     # don't copy the reST source
   116     copysource = False
   117     supported_image_types = ['image/svg+xml', 'image/png', 'image/gif',
   118                              'image/jpeg']
   119     supported_remote_images = False
   120 
   121     # don't add links
   122     add_permalinks = False
   123     # don't use # as current path. ePub check reject it.
   124     allow_sharp_as_current_path = False
   125     # don't add sidebar etc.
   126     embedded = True
   127     # disable download role
   128     download_support = False
   129     # dont' create links to original images from images
   130     html_scaled_image_link = False
   131     # don't generate search index or include search page
   132     search = False
   133 
   134     coverpage_name = COVERPAGE_NAME
   135     toctree_template = TOCTREE_TEMPLATE
   136     link_target_template = LINK_TARGET_TEMPLATE
   137     css_link_target_class = CSS_LINK_TARGET_CLASS
   138     guide_titles = GUIDE_TITLES
   139     media_types = MEDIA_TYPES
   140     refuri_re = REFURI_RE
   141     template_dir = ""
   142     doctype = ""
   143 
   144     def init(self) -> None:
   145 ... eliding lines 145-153 ...
   154 
   155     def create_build_info(self) -> BuildInfo:
   156         return BuildInfo(self.config, self.tags, ['html', 'epub'])
   157 
   158     def get_theme_config(self) -> Tuple[str, Dict]:
   159         return self.config.epub_theme, self.config.epub_theme_options
   160 
   161     # generic support functions
   162     def make_id(self, name: str) -> str:
   163         # id_cache is intentionally mutable
   164 ... eliding lines 164-169 ...
   170 
   171     def esc(self, name: str) -> str:
   172 ... eliding lines 172-181 ...
   182 
   183     def get_refnodes(self, doctree: Node, result: List[Dict[str, Any]]) -> List[Dict[str, Any]]:  # NOQA
   184 ... eliding lines 184-204 ...
   205 
   206     def check_refnodes(self, nodes: List[Dict[str, Any]]) -> None:
   207 ... eliding lines 207-217 ...
   218 
   219     def get_toc(self) -> None:
   220 ... eliding lines 220-232 ...
   233 
   234     def toc_add_files(self, refnodes: List[Dict[str, Any]]) -> None:
   235 ... eliding lines 235-254 ...
   255 
   256     def fix_fragment(self, prefix: str, fragment: str) -> str:
   257         """Return a href/id attribute with colons replaced by hyphens."""
   258         return prefix + fragment.replace(':', '-')
   259 
   260     def fix_ids(self, tree: nodes.document) -> None:
   261 ... eliding lines 261-291 ...
   267 ... eliding lines 267-273 ...
   292 
   293     def add_visible_links(self, tree: nodes.document, show_urls: str = 'inline') -> None:
   294 ... eliding lines 294-359 ...
   304 ... eliding lines 304-311 ...
   314 ... eliding lines 314-332 ...
   360 
   361     def write_doc(self, docname: str, doctree: nodes.document) -> None:
   362 ... eliding lines 362-369 ...
   370 
   371     def fix_genindex(self, tree: List[Tuple[str, List[Tuple[str, Any]]]]) -> None:
   372 ... eliding lines 372-387 ...
   388 
   389     def is_vector_graphics(self, filename: str) -> bool:
   390         """Does the filename extension indicate a vector graphic format?"""
   391         ext = path.splitext(filename)[-1]
   392         return ext in VECTOR_GRAPHICS_EXTENSIONS
   393 
   394     def copy_image_files_pil(self) -> None:
   395 ... eliding lines 395-431 ...
   432 
   433     def copy_image_files(self) -> None:
   434 ... eliding lines 434-445 ...
   446 
   447     def copy_download_files(self) -> None:
   448         pass
   449 
   450     def handle_page(self, pagename: str, addctx: Dict, templatename: str = 'page.html',
   451                     outfilename: str = None, event_arg: Any = None) -> None:
   452 ... eliding lines 452-462 ...
   463 
   464     def build_mimetype(self, outdir: str = None, outname: str = 'mimetype') -> None:
   465 ... eliding lines 465-474 ...
   475 
   476     def build_container(self, outdir: str = None, outname: str = 'META-INF/container.xml') -> None:  # NOQA
   477 ... eliding lines 477-487 ...
   488 
   489     def content_metadata(self) -> Dict[str, Any]:
   490 ... eliding lines 490-506 ...
   507 
   508     def build_content(self, outdir: str = None, outname: str = 'content.opf') -> None:
   509 ... eliding lines 509-625 ...
   626 
   627     def new_navpoint(self, node: Dict[str, Any], level: int, incr: bool = True) -> NavPoint:
   628 ... eliding lines 628-634 ...
   635 
   636     def build_navpoints(self, nodes: List[Dict[str, Any]]) -> List[NavPoint]:
   637 ... eliding lines 637-678 ...
   679 
   680     def toc_metadata(self, level: int, navpoints: List[NavPoint]) -> Dict[str, Any]:
   681 ... eliding lines 681-689 ...
   690 
   691     def build_toc(self, outdir: str = None, outname: str = 'toc.ncx') -> None:
   692 ... eliding lines 692-716 ...
   717 
   718     def build_epub(self, outdir: str = None, outname: str = None) -> None:
   719 ... eliding lines 719-738 ...
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 6

### RESPONSE
```
Now, let's look at the HTML builder to understand how it interacts with the viewcode extension:
```

### ACTION
```
str_replace_editor view /testbed/sphinx/builders/html/__init__.py --view_range 1 50
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/sphinx/builders/html/__init__.py:
     1	"""
     2	    sphinx.builders.html
     3	    ~~~~~~~~~~~~~~~~~~~~
     4	
     5	    Several HTML builders.
     6	
     7	    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
     8	    :license: BSD, see LICENSE for details.
     9	"""
    10	
    11	import html
    12	import os
    13	import posixpath
    14	import re
    15	import sys
    16	import warnings
    17	from os import path
    18	from typing import IO, Any, Dict, Iterable, Iterator, List, Set, Tuple
    19	from urllib.parse import quote
    20	
    21	from docutils import nodes
    22	from docutils.core import publish_parts
    23	from docutils.frontend import OptionParser
    24	from docutils.io import DocTreeInput, StringOutput
    25	from docutils.nodes import Node
    26	from docutils.utils import relative_path
    27	
    28	from sphinx import __display_version__, package_dir
    29	from sphinx.application import Sphinx
    30	from sphinx.builders import Builder
    31	from sphinx.config import ENUM, Config
    32	from sphinx.deprecation import RemovedInSphinx40Warning
    33	from sphinx.domains import Domain, Index, IndexEntry
    34	from sphinx.environment.adapters.asset import ImageAdapter
    35	from sphinx.environment.adapters.indexentries import IndexEntries
    36	from sphinx.environment.adapters.toctree import TocTree
    37	from sphinx.errors import ConfigError, ThemeError
    38	from sphinx.highlighting import PygmentsBridge
    39	from sphinx.locale import _, __
    40	from sphinx.search import js_index
    41	from sphinx.theming import HTMLThemeFactory
    42	from sphinx.util import logging, md5, progress_message, status_iterator
    43	from sphinx.util.docutils import is_html5_writer_available, new_document
    44	from sphinx.util.fileutil import copy_asset
    45	from sphinx.util.i18n import format_date
    46	from sphinx.util.inventory import InventoryFile
    47	from sphinx.util.matching import DOTFILES, Matcher, patmatch
    48	from sphinx.util.osutil import copyfile, ensuredir, os_path, relative_uri
    49	from sphinx.util.tags import Tags
    50	from sphinx.writers.html import HTMLTranslator, HTMLWriter
```

---

## STEP 7

### RESPONSE
```
Let's look at the documentation for the viewcode extension to understand its configuration options:
```

### ACTION
```
str_replace_editor view /testbed/doc/usage/extensions/viewcode.rst
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/doc/usage/extensions/viewcode.rst:
     1	:mod:`sphinx.ext.viewcode` -- Add links to highlighted source code
     2	==================================================================
     3	
     4	.. module:: sphinx.ext.viewcode
     5	   :synopsis: Add links to a highlighted version of the source code.
     6	.. moduleauthor:: Georg Brandl
     7	
     8	.. versionadded:: 1.0
     9	
    10	This extension looks at your Python object descriptions (``.. class::``, ``..
    11	function::`` etc.) and tries to find the source files where the objects are
    12	contained.  When found, a separate HTML page will be output for each module with
    13	a highlighted version of the source code, and a link will be added to all object
    14	descriptions that leads to the source code of the described object.  A link back
    15	from the source to the description will also be inserted.
    16	
    17	.. warning::
    18	
    19	   Basically, ``viewcode`` extension will import the modules being linked to.
    20	   If any modules have side effects on import, these will be executed when
    21	   ``sphinx-build`` is run.
    22	
    23	   If you document scripts (as opposed to library modules), make sure their
    24	   main routine is protected by a ``if __name__ == '__main__'`` condition.
    25	
    26	   In addition, if you don't want to import the modules by ``viewcode``,
    27	   you can tell the location of the location of source code to ``viewcode``
    28	   using the :event:`viewcode-find-source` event.
    29	
    30	   If :confval:`viewcode_follow_imported_members` is enabled,
    31	   you will also need to resolve imported attributes
    32	   using the :event:`viewcode-follow-imported` event.
    33	
    34	This extension works only on HTML related builders like ``html``,
    35	``applehelp``, ``devhelp``, ``htmlhelp``, ``qthelp`` and so on except
    36	``singlehtml``. By default ``epub`` builder doesn't
    37	support this extension (see :confval:`viewcode_enable_epub`).
    38	
    39	Configuration
    40	-------------
    41	
    42	.. confval:: viewcode_follow_imported_members
    43	
    44	   If this is ``True``, viewcode extension will emit
    45	   :event:`viewcode-follow-imported` event to resolve the name of the module
    46	   by other extensions.  The default is ``True``.
    47	
    48	   .. versionadded:: 1.3
    49	
    50	   .. versionchanged:: 1.8
    51	      Renamed from ``viewcode_import`` to ``viewcode_follow_imported_members``.
    52	
    53	.. confval:: viewcode_enable_epub
    54	
    55	   If this is ``True``, viewcode extension is also enabled even if you use
    56	   epub builders. This extension generates pages outside toctree, but this
    57	   is not preferred as epub format.
    58	
    59	   Until 1.4.x, this extension is always enabled. If you want to generate
    60	   epub as same as 1.4.x, you should set ``True``, but epub format checker's
    61	   score becomes worse.
    62	
    63	   The default is ``False``.
    64	
    65	   .. versionadded:: 1.5
    66	
    67	   .. warning::
    68	
    69	      Not all epub readers support pages generated by viewcode extension.
    70	      These readers ignore links to pages are not under toctree.
    71	
    72	      Some reader's rendering result are corrupted and
    73	      `epubcheck <https://github.com/IDPF/epubcheck>`_'s score
    74	      becomes worse even if the reader supports.
    75	
    76	.. event:: viewcode-find-source (app, modname)
    77	
    78	   .. versionadded:: 1.8
    79	
    80	   Find the source code for a module.
    81	   An event handler for this event should return
    82	   a tuple of the source code itself and a dictionary of tags.
    83	   The dictionary maps the name of a class, function, attribute, etc
    84	   to a tuple of its type, the start line number, and the end line number.
    85	   The type should be one of "class", "def", or "other".
    86	
    87	   :param app: The Sphinx application object.
    88	   :param modname: The name of the module to find source code for.
    89	
    90	.. event:: viewcode-follow-imported (app, modname, attribute)
    91	
    92	   .. versionadded:: 1.8
    93	
    94	   Find the name of the original module for an attribute.
    95	
    96	   :param app: The Sphinx application object.
    97	   :param modname: The name of the module that the attribute belongs to.
    98	   :param attribute: The name of the member to follow.
    99
```

---

## STEP 8

### RESPONSE
```
After examining the code, I've identified the issue. The problem is in the `viewcode.py` file, specifically in the `collect_pages` function. This function is responsible for generating the module pages for the viewcode extension, but it doesn't check if the builder is an epub builder and if `viewcode_enable_epub` is set to False.

The issue is that while the `doctree_read` function (lines 53-123) correctly checks for the epub builder and the `viewcode_enable_epub` setting (lines 59-60), the `collect_pages` function (lines 181-276) doesn't perform a similar check. This means that even though the links to the source code aren't added to the documentation when building for epub (due to the check in `doctree_read`), the module pages are still being generated.

The fix would be to add a similar check at the beginning of the `collect_pages` function to prevent it from generating module pages for epub builders when `viewcode_enable_epub` is False.
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. If you are certain that you have read all relevant files and identified the issue, run the submit command again to confirm.
```

---

## STEP 9

### ACTION
```
submit
```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/sphinx/ext/viewcode.py b/sphinx/ext/viewcode.py
--- a/sphinx/ext/viewcode.py
+++ b/sphinx/ext/viewcode.py
@@ -182,6 +182,10 @@ def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], Non
     env = app.builder.env
     if not hasattr(env, '_viewcode_modules'):
         return
+    if app.builder.name == "singlehtml":
+        return
+    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
+        return
     highlighter = app.builder.highlighter  # type: ignore
     urito = app.builder.get_relative_uri
 

```


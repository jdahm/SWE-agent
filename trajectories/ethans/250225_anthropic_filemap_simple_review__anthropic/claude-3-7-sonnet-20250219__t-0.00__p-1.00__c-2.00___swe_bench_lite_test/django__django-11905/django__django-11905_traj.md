# TRAJECTORY ANALYSIS

## Instance ID: django__django-11905

## Problem Statement
```
Prevent using __isnull lookup with non-boolean value.
Description
	 
		(last modified by Mariusz Felisiak)
	 
__isnull should not allow for non-boolean values. Using truthy/falsey doesn't promote INNER JOIN to an OUTER JOIN but works fine for a simple queries. Using non-boolean values is ​undocumented and untested. IMO we should raise an error for non-boolean values to avoid confusion and for consistency.

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to meet the requirements in the PR description. Let's start by exploring the repository to understand the codebase better.

## Step 1: Find and read code relevant to the PR description

First, let's explore the repository structure to get a better understanding of the codebase:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -v "test" | head -20
```

---

## STEP 2

### RESPONSE
```
Let's try a different approach to find files in the repository:
```

### ACTION
```
ls -la /testbed
```

### OBSERVATION
```
total 184
drwxrwxrwx   1 root root  4096 Oct 24 19:03 .
drwxr-xr-x   1 root root  4096 Mar 19 20:14 ..
-rw-r--r--   1 root root   782 Oct 24 19:03 .editorconfig
-rw-r--r--   1 root root    86 Oct 24 19:03 .eslintignore
-rw-r--r--   1 root root  1165 Oct 24 19:03 .eslintrc
drwxrwxrwx   1 root root  4096 Mar 19 20:14 .git
-rw-r--r--   1 root root   297 Oct 24 19:03 .gitattributes
-rw-r--r--   1 root root   353 Oct 24 19:03 .gitignore
-rw-r--r--   1 root root   164 Oct 24 19:03 .hgignore
drwxrwxrwx   2 root root  4096 Oct 24 19:03 .tx
-rw-r--r--   1 root root 36585 Oct 24 19:03 AUTHORS
-rw-r--r--   1 root root  1115 Oct 24 19:03 CONTRIBUTING.rst
drwxr-xr-x   2 root root  4096 Oct 24 19:03 Django.egg-info
-rw-r--r--   1 root root    51 Oct 24 19:03 FUNDING.yml
-rw-r--r--   1 root root   353 Oct 24 19:03 Gruntfile.js
-rw-r--r--   1 root root   311 Oct 24 19:03 INSTALL
-rw-r--r--   1 root root  1552 Oct 24 19:03 LICENSE
-rw-r--r--   1 root root 13231 Oct 24 19:03 LICENSE.python
-rw-r--r--   1 root root   307 Oct 24 19:03 MANIFEST.in
-rw-r--r--   1 root root  1900 Oct 24 19:03 README.rst
drwxrwxrwx  19 root root  4096 Oct 24 19:03 django
drwxrwxrwx  13 root root  4096 Oct 24 19:03 docs
drwxrwxrwx   2 root root  4096 Oct 24 19:03 extras
drwxrwxrwx   5 root root  4096 Oct 24 19:03 js_tests
-rw-r--r--   1 root root   347 Oct 24 19:03 package.json
drwxrwxrwx   2 root root  4096 Oct 24 19:03 scripts
-rw-r--r--   1 root root   390 Oct 24 19:03 setup.cfg
-rw-r--r--   1 root root  4700 Oct 24 19:03 setup.py
drwxrwxrwx 212 root root 12288 Oct 24 19:03 tests
-rw-r--r--   1 root root  1532 Oct 24 19:03 tox.ini
```

---

## STEP 3

### RESPONSE
```
Now let's look at the Django directory structure:
```

### ACTION
```
find /testbed/django -type d | sort
```

### OBSERVATION
```
/testbed/django
/testbed/django/__pycache__
/testbed/django/apps
/testbed/django/bin
/testbed/django/conf
/testbed/django/conf/app_template
/testbed/django/conf/app_template/migrations
/testbed/django/conf/locale
/testbed/django/conf/locale/af
/testbed/django/conf/locale/af/LC_MESSAGES
/testbed/django/conf/locale/ar
/testbed/django/conf/locale/ar/LC_MESSAGES
/testbed/django/conf/locale/ast
/testbed/django/conf/locale/ast/LC_MESSAGES
/testbed/django/conf/locale/az
/testbed/django/conf/locale/az/LC_MESSAGES
/testbed/django/conf/locale/be
/testbed/django/conf/locale/be/LC_MESSAGES
/testbed/django/conf/locale/bg
/testbed/django/conf/locale/bg/LC_MESSAGES
/testbed/django/conf/locale/bn
/testbed/django/conf/locale/bn/LC_MESSAGES
/testbed/django/conf/locale/br
/testbed/django/conf/locale/br/LC_MESSAGES
/testbed/django/conf/locale/bs
/testbed/django/conf/locale/bs/LC_MESSAGES
/testbed/django/conf/locale/ca
/testbed/django/conf/locale/ca/LC_MESSAGES
/testbed/django/conf/locale/cs
/testbed/django/conf/locale/cs/LC_MESSAGES
/testbed/django/conf/locale/cy
/testbed/django/conf/locale/cy/LC_MESSAGES
/testbed/django/conf/locale/da
/testbed/django/conf/locale/da/LC_MESSAGES
/testbed/django/conf/locale/de
/testbed/django/conf/locale/de/LC_MESSAGES
/testbed/django/conf/locale/de_CH
/testbed/django/conf/locale/dsb
/testbed/django/conf/locale/dsb/LC_MESSAGES
/testbed/django/conf/locale/el
/testbed/django/conf/locale/el/LC_MESSAGES
/testbed/django/conf/locale/en
/testbed/django/conf/locale/en/LC_MESSAGES
/testbed/django/conf/locale/en_AU
/testbed/django/conf/locale/en_AU/LC_MESSAGES
/testbed/django/conf/locale/en_GB
/testbed/django/conf/locale/en_GB/LC_MESSAGES
/testbed/django/conf/locale/eo
/testbed/django/conf/locale/eo/LC_MESSAGES
/testbed/django/conf/locale/es
/testbed/django/conf/locale/es/LC_MESSAGES
/testbed/django/conf/locale/es_AR
/testbed/django/conf/locale/es_AR/LC_MESSAGES
/testbed/django/conf/locale/es_CO
/testbed/django/conf/locale/es_CO/LC_MESSAGES
/testbed/django/conf/locale/es_MX
/testbed/django/conf/locale/es_MX/LC_MESSAGES
/testbed/django/conf/locale/es_NI
/testbed/django/conf/locale/es_PR
/testbed/django/conf/locale/es_VE
/testbed/django/conf/locale/es_VE/LC_MESSAGES
/testbed/django/conf/locale/et
/testbed/django/conf/locale/et/LC_MESSAGES
/testbed/django/conf/locale/eu
/testbed/django/conf/locale/eu/LC_MESSAGES
/testbed/django/conf/locale/fa
/testbed/django/conf/locale/fa/LC_MESSAGES
/testbed/django/conf/locale/fi
/testbed/django/conf/locale/fi/LC_MESSAGES
/testbed/django/conf/locale/fr
/testbed/django/conf/locale/fr/LC_MESSAGES
/testbed/django/conf/locale/fy
/testbed/django/conf/locale/fy/LC_MESSAGES
/testbed/django/conf/locale/ga
/testbed/django/conf/locale/ga/LC_MESSAGES
/testbed/django/conf/locale/gd
/testbed/django/conf/locale/gd/LC_MESSAGES
/testbed/django/conf/locale/gl
/testbed/django/conf/locale/gl/LC_MESSAGES
/testbed/django/conf/locale/he
/testbed/django/conf/locale/he/LC_MESSAGES
/testbed/django/conf/locale/hi
/testbed/django/conf/locale/hi/LC_MESSAGES
/testbed/django/conf/locale/hr
/testbed/django/conf/locale/hr/LC_MESSAGES
/testbed/django/conf/locale/hsb
/testbed/django/conf/locale/hsb/LC_MESSAGES
/testbed/django/conf/locale/hu
/testbed/django/conf/locale/hu/LC_MESSAGES
/testbed/django/conf/locale/hy
/testbed/django/conf/locale/hy/LC_MESSAGES
/testbed/django/conf/locale/ia
/testbed/django/conf/locale/ia/LC_MESSAGES
/testbed/django/conf/locale/id
/testbed/django/conf/locale/id/LC_MESSAGES
/testbed/django/conf/locale/io
/testbed/django/conf/locale/io/LC_MESSAGES
/testbed/django/conf/locale/is
/testbed/django/conf/locale/is/LC_MESSAGES
/testbed/django/conf/locale/it
/testbed/django/conf/locale/it/LC_MESSAGES
/testbed/django/conf/locale/ja
/testbed/django/conf/locale/ja/LC_MESSAGES
/testbed/django/conf/locale/ka
/testbed/django/conf/locale/ka/LC_MESSAGES
/testbed/django/conf/locale/kab
/testbed/django/conf/locale/kab/LC_MESSAGES
/testbed/django/conf/locale/kk
/testbed/django/conf/locale/kk/LC_MESSAGES
/testbed/django/conf/locale/km
/testbed/django/conf/locale/km/LC_MESSAGES
/testbed/django/conf/locale/kn
/testbed/django/conf/locale/kn/LC_MESSAGES
/testbed/django/conf/locale/ko
/testbed/django/conf/locale/ko/LC_MESSAGES
/testbed/django/conf/locale/lb
/testbed/django/conf/locale/lb/LC_MESSAGES
/testbed/django/conf/locale/lt
/testbed/django/conf/locale/lt/LC_MESSAGES
/testbed/django/conf/locale/lv
/testbed/django/conf/locale/lv/LC_MESSAGES
/testbed/django/conf/locale/mk
/testbed/django/conf/locale/mk/LC_MESSAGES
/testbed/django/conf/locale/ml
/testbed/django/conf/locale/ml/LC_MESSAGES
/testbed/django/conf/locale/mn
/testbed/django/conf/locale/mn/LC_MESSAGES
/testbed/django/conf/locale/mr
/testbed/django/conf/locale/mr/LC_MESSAGES
/testbed/django/conf/locale/my
/testbed/django/conf/locale/my/LC_MESSAGES
/testbed/django/conf/locale/nb
/testbed/django/conf/locale/nb/LC_MESSAGES
/testbed/django/conf/locale/ne
/testbed/django/conf/locale/ne/LC_MESSAGES
/testbed/django/conf/locale/nl
/testbed/django/conf/locale/nl/LC_MESSAGES
/testbed/django/conf/locale/nn
/testbed/django/conf/locale/nn/LC_MESSAGES
/testbed/django/conf/locale/os
/testbed/django/conf/locale/os/LC_MESSAGES
/testbed/django/conf/locale/pa
/testbed/django/conf/locale/pa/LC_MESSAGES
/testbed/django/conf/locale/pl
/testbed/django/conf/locale/pl/LC_MESSAGES
/testbed/django/conf/locale/pt
/testbed/django/conf/locale/pt/LC_MESSAGES
/testbed/django/conf/locale/pt_BR
/testbed/django/conf/locale/pt_BR/LC_MESSAGES
/testbed/django/conf/locale/ro
/testbed/django/conf/locale/ro/LC_MESSAGES
/testbed/django/conf/locale/ru
/testbed/django/conf/locale/ru/LC_MESSAGES
/testbed/django/conf/locale/sk
/testbed/django/conf/locale/sk/LC_MESSAGES
/testbed/django/conf/locale/sl
/testbed/django/conf/locale/sl/LC_MESSAGES
/testbed/django/conf/locale/sq
/testbed/django/conf/locale/sq/LC_MESSAGES
/testbed/django/conf/locale/sr
/testbed/django/conf/locale/sr/LC_MESSAGES
/testbed/django/conf/locale/sr_Latn
/testbed/django/conf/locale/sr_Latn/LC_MESSAGES
/testbed/django/conf/locale/sv
/testbed/django/conf/locale/sv/LC_MESSAGES
/testbed/django/conf/locale/sw
/testbed/django/conf/locale/sw/LC_MESSAGES
/testbed/django/conf/locale/ta
/testbed/django/conf/locale/ta/LC_MESSAGES
/testbed/django/conf/locale/te
/testbed/django/conf/locale/te/LC_MESSAGES
/testbed/django/conf/locale/th
/testbed/django/conf/locale/th/LC_MESSAGES
/testbed/django/conf/locale/tr
/testbed/django/conf/locale/tr/LC_MESSAGES
/testbed/django/conf/locale/tt
/testbed/django/conf/locale/tt/LC_MESSAGES
/testbed/django/conf/locale/udm
/testbed/django/conf/locale/udm/LC_MESSAGES
/testbed/django/conf/locale/uk
/testbed/django/conf/locale/uk/LC_MESSAGES
/testbed/django/conf/locale/ur
/testbed/django/conf/locale/ur/LC_MESSAGES
/testbed/django/conf/locale/vi
/testbed/django/conf/locale/vi/LC_MESSAGES
/testbed/django/conf/locale/zh_Hans
/testbed/django/conf/locale/zh_Hans/LC_MESSAGES
/testbed/django/conf/locale/zh_Hant
/testbed/django/conf/locale/zh_Hant/LC_MESSAGES
/testbed/django/conf/project_template
/testbed/django/conf/project_template/project_name
/testbed/django/conf/urls
/testbed/django/contrib
/testbed/django/contrib/admin
/testbed/django/contrib/admin/bin
/testbed/django/contrib/admin/locale
/testbed/django/contrib/admin/locale/af
/testbed/django/contrib/admin/locale/af/LC_MESSAGES
/testbed/django/contrib/admin/locale/am
/testbed/django/contrib/admin/locale/am/LC_MESSAGES
/testbed/django/contrib/admin/locale/ar
/testbed/django/contrib/admin/locale/ar/LC_MESSAGES
/testbed/django/contrib/admin/locale/ast
/testbed/django/contrib/admin/locale/ast/LC_MESSAGES
/testbed/django/contrib/admin/locale/az
/testbed/django/contrib/admin/locale/az/LC_MESSAGES
/testbed/django/contrib/admin/locale/be
/testbed/django/contrib/admin/locale/be/LC_MESSAGES
/testbed/django/contrib/admin/locale/bg
/testbed/django/contrib/admin/locale/bg/LC_MESSAGES
/testbed/django/contrib/admin/locale/bn
/testbed/django/contrib/admin/locale/bn/LC_MESSAGES
/testbed/django/contrib/admin/locale/br
/testbed/django/contrib/admin/locale/br/LC_MESSAGES
/testbed/django/contrib/admin/locale/bs
/testbed/django/contrib/admin/locale/bs/LC_MESSAGES
/testbed/django/contrib/admin/locale/ca
/testbed/django/contrib/admin/locale/ca/LC_MESSAGES
/testbed/django/contrib/admin/locale/cs
/testbed/django/contrib/admin/locale/cs/LC_MESSAGES
/testbed/django/contrib/admin/locale/cy
/testbed/django/contrib/admin/locale/cy/LC_MESSAGES
/testbed/django/contrib/admin/locale/da
/testbed/django/contrib/admin/locale/da/LC_MESSAGES
/testbed/django/contrib/admin/locale/de
/testbed/django/contrib/admin/locale/de/LC_MESSAGES
/testbed/django/contrib/admin/locale/dsb
/testbed/django/contrib/admin/locale/dsb/LC_MESSAGES
/testbed/django/contrib/admin/locale/el
/testbed/django/contrib/admin/locale/el/LC_MESSAGES
/testbed/django/contrib/admin/locale/en
/testbed/django/contrib/admin/locale/en/LC_MESSAGES
/testbed/django/contrib/admin/locale/en_AU
/testbed/django/contrib/admin/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/admin/locale/en_GB
/testbed/django/contrib/admin/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/admin/locale/eo
/testbed/django/contrib/admin/locale/eo/LC_MESSAGES
/testbed/django/contrib/admin/locale/es
/testbed/django/contrib/admin/locale/es/LC_MESSAGES
/testbed/django/contrib/admin/locale/es_AR
/testbed/django/contrib/admin/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/admin/locale/es_CO
/testbed/django/contrib/admin/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/admin/locale/es_MX
/testbed/django/contrib/admin/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/admin/locale/es_VE
/testbed/django/contrib/admin/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/admin/locale/et
/testbed/django/contrib/admin/locale/et/LC_MESSAGES
/testbed/django/contrib/admin/locale/eu
/testbed/django/contrib/admin/locale/eu/LC_MESSAGES
/testbed/django/contrib/admin/locale/fa
/testbed/django/contrib/admin/locale/fa/LC_MESSAGES
/testbed/django/contrib/admin/locale/fi
/testbed/django/contrib/admin/locale/fi/LC_MESSAGES
/testbed/django/contrib/admin/locale/fr
/testbed/django/contrib/admin/locale/fr/LC_MESSAGES
/testbed/django/contrib/admin/locale/fy
/testbed/django/contrib/admin/locale/fy/LC_MESSAGES
/testbed/django/contrib/admin/locale/ga
/testbed/django/contrib/admin/locale/ga/LC_MESSAGES
/testbed/django/contrib/admin/locale/gd
/testbed/django/contrib/admin/locale/gd/LC_MESSAGES
/testbed/django/contrib/admin/locale/gl
/testbed/django/contrib/admin/locale/gl/LC_MESSAGES
/testbed/django/contrib/admin/locale/he
/testbed/django/contrib/admin/locale/he/LC_MESSAGES
/testbed/django/contrib/admin/locale/hi
/testbed/django/contrib/admin/locale/hi/LC_MESSAGES
/testbed/django/contrib/admin/locale/hr
/testbed/django/contrib/admin/locale/hr/LC_MESSAGES
/testbed/django/contrib/admin/locale/hsb
/testbed/django/contrib/admin/locale/hsb/LC_MESSAGES
/testbed/django/contrib/admin/locale/hu
/testbed/django/contrib/admin/locale/hu/LC_MESSAGES
/testbed/django/contrib/admin/locale/hy
/testbed/django/contrib/admin/locale/hy/LC_MESSAGES
/testbed/django/contrib/admin/locale/ia
/testbed/django/contrib/admin/locale/ia/LC_MESSAGES
/testbed/django/contrib/admin/locale/id
/testbed/django/contrib/admin/locale/id/LC_MESSAGES
/testbed/django/contrib/admin/locale/io
/testbed/django/contrib/admin/locale/io/LC_MESSAGES
/testbed/django/contrib/admin/locale/is
/testbed/django/contrib/admin/locale/is/LC_MESSAGES
/testbed/django/contrib/admin/locale/it
/testbed/django/contrib/admin/locale/it/LC_MESSAGES
/testbed/django/contrib/admin/locale/ja
/testbed/django/contrib/admin/locale/ja/LC_MESSAGES
/testbed/django/contrib/admin/locale/ka
/testbed/django/contrib/admin/locale/ka/LC_MESSAGES
/testbed/django/contrib/admin/locale/kab
/testbed/django/contrib/admin/locale/kab/LC_MESSAGES
/testbed/django/contrib/admin/locale/kk
/testbed/django/contrib/admin/locale/kk/LC_MESSAGES
/testbed/django/contrib/admin/locale/km
/testbed/django/contrib/admin/locale/km/LC_MESSAGES
/testbed/django/contrib/admin/locale/kn
/testbed/django/contrib/admin/locale/kn/LC_MESSAGES
/testbed/django/contrib/admin/locale/ko
/testbed/django/contrib/admin/locale/ko/LC_MESSAGES
/testbed/django/contrib/admin/locale/lb
/testbed/django/contrib/admin/locale/lb/LC_MESSAGES
/testbed/django/contrib/admin/locale/lt
/testbed/django/contrib/admin/locale/lt/LC_MESSAGES
/testbed/django/contrib/admin/locale/lv
/testbed/django/contrib/admin/locale/lv/LC_MESSAGES
/testbed/django/contrib/admin/locale/mk
/testbed/django/contrib/admin/locale/mk/LC_MESSAGES
/testbed/django/contrib/admin/locale/ml
/testbed/django/contrib/admin/locale/ml/LC_MESSAGES
/testbed/django/contrib/admin/locale/mn
/testbed/django/contrib/admin/locale/mn/LC_MESSAGES
/testbed/django/contrib/admin/locale/mr
/testbed/django/contrib/admin/locale/mr/LC_MESSAGES
/testbed/django/contrib/admin/locale/my
/testbed/django/contrib/admin/locale/my/LC_MESSAGES
/testbed/django/contrib/admin/locale/nb
/testbed/django/contrib/admin/locale/nb/LC_MESSAGES
/testbed/django/contrib/admin/locale/ne
/testbed/django/contrib/admin/locale/ne/LC_MESSAGES
/testbed/django/contrib/admin/locale/nl
/testbed/django/contrib/admin/locale/nl/LC_MESSAGES
/testbed/django/contrib/admin/locale/nn
/testbed/django/contrib/admin/locale/nn/LC_MESSAGES
/testbed/django/contrib/admin/locale/os
/testbed/django/contrib/admin/locale/os/LC_MESSAGES
/testbed/django/contrib/admin/locale/pa
/testbed/django/contrib/admin/locale/pa/LC_MESSAGES
/testbed/django/contrib/admin/locale/pl
/testbed/django/contrib/admin/locale/pl/LC_MESSAGES
/testbed/django/contrib/admin/locale/pt
/testbed/django/contrib/admin/locale/pt/LC_MESSAGES
/testbed/django/contrib/admin/locale/pt_BR
/testbed/django/contrib/admin/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/admin/locale/ro
/testbed/django/contrib/admin/locale/ro/LC_MESSAGES
/testbed/django/contrib/admin/locale/ru
/testbed/django/contrib/admin/locale/ru/LC_MESSAGES
/testbed/django/contrib/admin/locale/sk
/testbed/django/contrib/admin/locale/sk/LC_MESSAGES
/testbed/django/contrib/admin/locale/sl
/testbed/django/contrib/admin/locale/sl/LC_MESSAGES
/testbed/django/contrib/admin/locale/sq
/testbed/django/contrib/admin/locale/sq/LC_MESSAGES
/testbed/django/contrib/admin/locale/sr
/testbed/django/contrib/admin/locale/sr/LC_MESSAGES
/testbed/django/contrib/admin/locale/sr_Latn
/testbed/django/contrib/admin/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/admin/locale/sv
/testbed/django/contrib/admin/locale/sv/LC_MESSAGES
/testbed/django/contrib/admin/locale/sw
/testbed/django/contrib/admin/locale/sw/LC_MESSAGES
/testbed/django/contrib/admin/locale/ta
/testbed/django/contrib/admin/locale/ta/LC_MESSAGES
/testbed/django/contrib/admin/locale/te
/testbed/django/contrib/admin/locale/te/LC_MESSAGES
/testbed/django/contrib/admin/locale/th
/testbed/django/contrib/admin/locale/th/LC_MESSAGES
/testbed/django/contrib/admin/locale/tr
/testbed/django/contrib/admin/locale/tr/LC_MESSAGES
/testbed/django/contrib/admin/locale/tt
/testbed/django/contrib/admin/locale/tt/LC_MESSAGES
/testbed/django/contrib/admin/locale/udm
/testbed/django/contrib/admin/locale/udm/LC_MESSAGES
/testbed/django/contrib/admin/locale/uk
/testbed/django/contrib/admin/locale/uk/LC_MESSAGES
/testbed/django/contrib/admin/locale/ur
/testbed/django/contrib/admin/locale/ur/LC_MESSAGES
/testbed/django/contrib/admin/locale/vi
/testbed/django/contrib/admin/locale/vi/LC_MESSAGES
/testbed/django/contrib/admin/locale/zh_Hans
/testbed/django/contrib/admin/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/admin/locale/zh_Hant
/testbed/django/contrib/admin/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/admin/migrations
/testbed/django/contrib/admin/static
/testbed/django/contrib/admin/static/admin
/testbed/django/contrib/admin/static/admin/css
/testbed/django/contrib/admin/static/admin/css/vendor
/testbed/django/contrib/admin/static/admin/css/vendor/select2
/testbed/django/contrib/admin/static/admin/fonts
/testbed/django/contrib/admin/static/admin/img
/testbed/django/contrib/admin/static/admin/img/gis
/testbed/django/contrib/admin/static/admin/js
/testbed/django/contrib/admin/static/admin/js/admin
/testbed/django/contrib/admin/static/admin/js/vendor
/testbed/django/contrib/admin/static/admin/js/vendor/jquery
/testbed/django/contrib/admin/static/admin/js/vendor/select2
/testbed/django/contrib/admin/static/admin/js/vendor/select2/i18n
/testbed/django/contrib/admin/static/admin/js/vendor/xregexp
/testbed/django/contrib/admin/templates
/testbed/django/contrib/admin/templates/admin
/testbed/django/contrib/admin/templates/admin/auth
/testbed/django/contrib/admin/templates/admin/auth/user
/testbed/django/contrib/admin/templates/admin/edit_inline
/testbed/django/contrib/admin/templates/admin/includes
/testbed/django/contrib/admin/templates/admin/widgets
/testbed/django/contrib/admin/templates/registration
/testbed/django/contrib/admin/templatetags
/testbed/django/contrib/admin/views
/testbed/django/contrib/admindocs
/testbed/django/contrib/admindocs/locale
/testbed/django/contrib/admindocs/locale/af
/testbed/django/contrib/admindocs/locale/af/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ar
/testbed/django/contrib/admindocs/locale/ar/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ast
/testbed/django/contrib/admindocs/locale/ast/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/az
/testbed/django/contrib/admindocs/locale/az/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/be
/testbed/django/contrib/admindocs/locale/be/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/bg
/testbed/django/contrib/admindocs/locale/bg/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/bn
/testbed/django/contrib/admindocs/locale/bn/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/br
/testbed/django/contrib/admindocs/locale/br/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/bs
/testbed/django/contrib/admindocs/locale/bs/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ca
/testbed/django/contrib/admindocs/locale/ca/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/cs
/testbed/django/contrib/admindocs/locale/cs/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/cy
/testbed/django/contrib/admindocs/locale/cy/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/da
/testbed/django/contrib/admindocs/locale/da/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/de
/testbed/django/contrib/admindocs/locale/de/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/dsb
/testbed/django/contrib/admindocs/locale/dsb/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/el
/testbed/django/contrib/admindocs/locale/el/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/en
/testbed/django/contrib/admindocs/locale/en/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/en_AU
/testbed/django/contrib/admindocs/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/en_GB
/testbed/django/contrib/admindocs/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/eo
/testbed/django/contrib/admindocs/locale/eo/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/es
/testbed/django/contrib/admindocs/locale/es/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/es_AR
/testbed/django/contrib/admindocs/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/es_CO
/testbed/django/contrib/admindocs/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/es_MX
/testbed/django/contrib/admindocs/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/es_VE
/testbed/django/contrib/admindocs/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/et
/testbed/django/contrib/admindocs/locale/et/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/eu
/testbed/django/contrib/admindocs/locale/eu/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/fa
/testbed/django/contrib/admindocs/locale/fa/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/fi
/testbed/django/contrib/admindocs/locale/fi/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/fr
/testbed/django/contrib/admindocs/locale/fr/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/fy
/testbed/django/contrib/admindocs/locale/fy/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ga
/testbed/django/contrib/admindocs/locale/ga/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/gd
/testbed/django/contrib/admindocs/locale/gd/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/gl
/testbed/django/contrib/admindocs/locale/gl/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/he
/testbed/django/contrib/admindocs/locale/he/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/hi
/testbed/django/contrib/admindocs/locale/hi/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/hr
/testbed/django/contrib/admindocs/locale/hr/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/hsb
/testbed/django/contrib/admindocs/locale/hsb/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/hu
/testbed/django/contrib/admindocs/locale/hu/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ia
/testbed/django/contrib/admindocs/locale/ia/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/id
/testbed/django/contrib/admindocs/locale/id/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/io
/testbed/django/contrib/admindocs/locale/io/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/is
/testbed/django/contrib/admindocs/locale/is/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/it
/testbed/django/contrib/admindocs/locale/it/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ja
/testbed/django/contrib/admindocs/locale/ja/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ka
/testbed/django/contrib/admindocs/locale/ka/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/kab
/testbed/django/contrib/admindocs/locale/kab/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/kk
/testbed/django/contrib/admindocs/locale/kk/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/km
/testbed/django/contrib/admindocs/locale/km/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/kn
/testbed/django/contrib/admindocs/locale/kn/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ko
/testbed/django/contrib/admindocs/locale/ko/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/lb
/testbed/django/contrib/admindocs/locale/lb/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/lt
/testbed/django/contrib/admindocs/locale/lt/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/lv
/testbed/django/contrib/admindocs/locale/lv/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/mk
/testbed/django/contrib/admindocs/locale/mk/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ml
/testbed/django/contrib/admindocs/locale/ml/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/mn
/testbed/django/contrib/admindocs/locale/mn/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/mr
/testbed/django/contrib/admindocs/locale/mr/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/my
/testbed/django/contrib/admindocs/locale/my/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/nb
/testbed/django/contrib/admindocs/locale/nb/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ne
/testbed/django/contrib/admindocs/locale/ne/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/nl
/testbed/django/contrib/admindocs/locale/nl/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/nn
/testbed/django/contrib/admindocs/locale/nn/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/os
/testbed/django/contrib/admindocs/locale/os/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/pa
/testbed/django/contrib/admindocs/locale/pa/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/pl
/testbed/django/contrib/admindocs/locale/pl/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/pt
/testbed/django/contrib/admindocs/locale/pt/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/pt_BR
/testbed/django/contrib/admindocs/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ro
/testbed/django/contrib/admindocs/locale/ro/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ru
/testbed/django/contrib/admindocs/locale/ru/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sk
/testbed/django/contrib/admindocs/locale/sk/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sl
/testbed/django/contrib/admindocs/locale/sl/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sq
/testbed/django/contrib/admindocs/locale/sq/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sr
/testbed/django/contrib/admindocs/locale/sr/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sr_Latn
/testbed/django/contrib/admindocs/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sv
/testbed/django/contrib/admindocs/locale/sv/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/sw
/testbed/django/contrib/admindocs/locale/sw/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ta
/testbed/django/contrib/admindocs/locale/ta/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/te
/testbed/django/contrib/admindocs/locale/te/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/th
/testbed/django/contrib/admindocs/locale/th/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/tr
/testbed/django/contrib/admindocs/locale/tr/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/tt
/testbed/django/contrib/admindocs/locale/tt/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/udm
/testbed/django/contrib/admindocs/locale/udm/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/uk
/testbed/django/contrib/admindocs/locale/uk/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/ur
/testbed/django/contrib/admindocs/locale/ur/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/vi
/testbed/django/contrib/admindocs/locale/vi/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/zh_Hans
/testbed/django/contrib/admindocs/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/admindocs/locale/zh_Hant
/testbed/django/contrib/admindocs/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/admindocs/templates
/testbed/django/contrib/admindocs/templates/admin_doc
/testbed/django/contrib/auth
/testbed/django/contrib/auth/handlers
/testbed/django/contrib/auth/locale
/testbed/django/contrib/auth/locale/af
/testbed/django/contrib/auth/locale/af/LC_MESSAGES
/testbed/django/contrib/auth/locale/ar
/testbed/django/contrib/auth/locale/ar/LC_MESSAGES
/testbed/django/contrib/auth/locale/ast
/testbed/django/contrib/auth/locale/ast/LC_MESSAGES
/testbed/django/contrib/auth/locale/az
/testbed/django/contrib/auth/locale/az/LC_MESSAGES
/testbed/django/contrib/auth/locale/be
/testbed/django/contrib/auth/locale/be/LC_MESSAGES
/testbed/django/contrib/auth/locale/bg
/testbed/django/contrib/auth/locale/bg/LC_MESSAGES
/testbed/django/contrib/auth/locale/bn
/testbed/django/contrib/auth/locale/bn/LC_MESSAGES
/testbed/django/contrib/auth/locale/br
/testbed/django/contrib/auth/locale/br/LC_MESSAGES
/testbed/django/contrib/auth/locale/bs
/testbed/django/contrib/auth/locale/bs/LC_MESSAGES
/testbed/django/contrib/auth/locale/ca
/testbed/django/contrib/auth/locale/ca/LC_MESSAGES
/testbed/django/contrib/auth/locale/cs
/testbed/django/contrib/auth/locale/cs/LC_MESSAGES
/testbed/django/contrib/auth/locale/cy
/testbed/django/contrib/auth/locale/cy/LC_MESSAGES
/testbed/django/contrib/auth/locale/da
/testbed/django/contrib/auth/locale/da/LC_MESSAGES
/testbed/django/contrib/auth/locale/de
/testbed/django/contrib/auth/locale/de/LC_MESSAGES
/testbed/django/contrib/auth/locale/dsb
/testbed/django/contrib/auth/locale/dsb/LC_MESSAGES
/testbed/django/contrib/auth/locale/el
/testbed/django/contrib/auth/locale/el/LC_MESSAGES
/testbed/django/contrib/auth/locale/en
/testbed/django/contrib/auth/locale/en/LC_MESSAGES
/testbed/django/contrib/auth/locale/en_AU
/testbed/django/contrib/auth/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/auth/locale/en_GB
/testbed/django/contrib/auth/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/auth/locale/eo
/testbed/django/contrib/auth/locale/eo/LC_MESSAGES
/testbed/django/contrib/auth/locale/es
/testbed/django/contrib/auth/locale/es/LC_MESSAGES
/testbed/django/contrib/auth/locale/es_AR
/testbed/django/contrib/auth/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/auth/locale/es_CO
/testbed/django/contrib/auth/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/auth/locale/es_MX
/testbed/django/contrib/auth/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/auth/locale/es_VE
/testbed/django/contrib/auth/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/auth/locale/et
/testbed/django/contrib/auth/locale/et/LC_MESSAGES
/testbed/django/contrib/auth/locale/eu
/testbed/django/contrib/auth/locale/eu/LC_MESSAGES
/testbed/django/contrib/auth/locale/fa
/testbed/django/contrib/auth/locale/fa/LC_MESSAGES
/testbed/django/contrib/auth/locale/fi
/testbed/django/contrib/auth/locale/fi/LC_MESSAGES
/testbed/django/contrib/auth/locale/fr
/testbed/django/contrib/auth/locale/fr/LC_MESSAGES
/testbed/django/contrib/auth/locale/fy
/testbed/django/contrib/auth/locale/fy/LC_MESSAGES
/testbed/django/contrib/auth/locale/ga
/testbed/django/contrib/auth/locale/ga/LC_MESSAGES
/testbed/django/contrib/auth/locale/gd
/testbed/django/contrib/auth/locale/gd/LC_MESSAGES
/testbed/django/contrib/auth/locale/gl
/testbed/django/contrib/auth/locale/gl/LC_MESSAGES
/testbed/django/contrib/auth/locale/he
/testbed/django/contrib/auth/locale/he/LC_MESSAGES
/testbed/django/contrib/auth/locale/hi
/testbed/django/contrib/auth/locale/hi/LC_MESSAGES
/testbed/django/contrib/auth/locale/hr
/testbed/django/contrib/auth/locale/hr/LC_MESSAGES
/testbed/django/contrib/auth/locale/hsb
/testbed/django/contrib/auth/locale/hsb/LC_MESSAGES
/testbed/django/contrib/auth/locale/hu
/testbed/django/contrib/auth/locale/hu/LC_MESSAGES
/testbed/django/contrib/auth/locale/hy
/testbed/django/contrib/auth/locale/hy/LC_MESSAGES
/testbed/django/contrib/auth/locale/ia
/testbed/django/contrib/auth/locale/ia/LC_MESSAGES
/testbed/django/contrib/auth/locale/id
/testbed/django/contrib/auth/locale/id/LC_MESSAGES
/testbed/django/contrib/auth/locale/io
/testbed/django/contrib/auth/locale/io/LC_MESSAGES
/testbed/django/contrib/auth/locale/is
/testbed/django/contrib/auth/locale/is/LC_MESSAGES
/testbed/django/contrib/auth/locale/it
/testbed/django/contrib/auth/locale/it/LC_MESSAGES
/testbed/django/contrib/auth/locale/ja
/testbed/django/contrib/auth/locale/ja/LC_MESSAGES
/testbed/django/contrib/auth/locale/ka
/testbed/django/contrib/auth/locale/ka/LC_MESSAGES
/testbed/django/contrib/auth/locale/kab
/testbed/django/contrib/auth/locale/kab/LC_MESSAGES
/testbed/django/contrib/auth/locale/kk
/testbed/django/contrib/auth/locale/kk/LC_MESSAGES
/testbed/django/contrib/auth/locale/km
/testbed/django/contrib/auth/locale/km/LC_MESSAGES
/testbed/django/contrib/auth/locale/kn
/testbed/django/contrib/auth/locale/kn/LC_MESSAGES
/testbed/django/contrib/auth/locale/ko
/testbed/django/contrib/auth/locale/ko/LC_MESSAGES
/testbed/django/contrib/auth/locale/lb
/testbed/django/contrib/auth/locale/lb/LC_MESSAGES
/testbed/django/contrib/auth/locale/lt
/testbed/django/contrib/auth/locale/lt/LC_MESSAGES
/testbed/django/contrib/auth/locale/lv
/testbed/django/contrib/auth/locale/lv/LC_MESSAGES
/testbed/django/contrib/auth/locale/mk
/testbed/django/contrib/auth/locale/mk/LC_MESSAGES
/testbed/django/contrib/auth/locale/ml
/testbed/django/contrib/auth/locale/ml/LC_MESSAGES
/testbed/django/contrib/auth/locale/mn
/testbed/django/contrib/auth/locale/mn/LC_MESSAGES
/testbed/django/contrib/auth/locale/mr
/testbed/django/contrib/auth/locale/mr/LC_MESSAGES
/testbed/django/contrib/auth/locale/my
/testbed/django/contrib/auth/locale/my/LC_MESSAGES
/testbed/django/contrib/auth/locale/nb
/testbed/django/contrib/auth/locale/nb/LC_MESSAGES
/testbed/django/contrib/auth/locale/ne
/testbed/django/contrib/auth/locale/ne/LC_MESSAGES
/testbed/django/contrib/auth/locale/nl
/testbed/django/contrib/auth/locale/nl/LC_MESSAGES
/testbed/django/contrib/auth/locale/nn
/testbed/django/contrib/auth/locale/nn/LC_MESSAGES
/testbed/django/contrib/auth/locale/os
/testbed/django/contrib/auth/locale/os/LC_MESSAGES
/testbed/django/contrib/auth/locale/pa
/testbed/django/contrib/auth/locale/pa/LC_MESSAGES
/testbed/django/contrib/auth/locale/pl
/testbed/django/contrib/auth/locale/pl/LC_MESSAGES
/testbed/django/contrib/auth/locale/pt
/testbed/django/contrib/auth/locale/pt/LC_MESSAGES
/testbed/django/contrib/auth/locale/pt_BR
/testbed/django/contrib/auth/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/auth/locale/ro
/testbed/django/contrib/auth/locale/ro/LC_MESSAGES
/testbed/django/contrib/auth/locale/ru
/testbed/django/contrib/auth/locale/ru/LC_MESSAGES
/testbed/django/contrib/auth/locale/sk
/testbed/django/contrib/auth/locale/sk/LC_MESSAGES
/testbed/django/contrib/auth/locale/sl
/testbed/django/contrib/auth/locale/sl/LC_MESSAGES
/testbed/django/contrib/auth/locale/sq
/testbed/django/contrib/auth/locale/sq/LC_MESSAGES
/testbed/django/contrib/auth/locale/sr
/testbed/django/contrib/auth/locale/sr/LC_MESSAGES
/testbed/django/contrib/auth/locale/sr_Latn
/testbed/django/contrib/auth/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/auth/locale/sv
/testbed/django/contrib/auth/locale/sv/LC_MESSAGES
/testbed/django/contrib/auth/locale/sw
/testbed/django/contrib/auth/locale/sw/LC_MESSAGES
/testbed/django/contrib/auth/locale/ta
/testbed/django/contrib/auth/locale/ta/LC_MESSAGES
/testbed/django/contrib/auth/locale/te
/testbed/django/contrib/auth/locale/te/LC_MESSAGES
/testbed/django/contrib/auth/locale/th
/testbed/django/contrib/auth/locale/th/LC_MESSAGES
/testbed/django/contrib/auth/locale/tr
/testbed/django/contrib/auth/locale/tr/LC_MESSAGES
/testbed/django/contrib/auth/locale/tt
/testbed/django/contrib/auth/locale/tt/LC_MESSAGES
/testbed/django/contrib/auth/locale/udm
/testbed/django/contrib/auth/locale/udm/LC_MESSAGES
/testbed/django/contrib/auth/locale/uk
/testbed/django/contrib/auth/locale/uk/LC_MESSAGES
/testbed/django/contrib/auth/locale/ur
/testbed/django/contrib/auth/locale/ur/LC_MESSAGES
/testbed/django/contrib/auth/locale/vi
/testbed/django/contrib/auth/locale/vi/LC_MESSAGES
/testbed/django/contrib/auth/locale/zh_Hans
/testbed/django/contrib/auth/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/auth/locale/zh_Hant
/testbed/django/contrib/auth/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/auth/management
/testbed/django/contrib/auth/management/commands
/testbed/django/contrib/auth/migrations
/testbed/django/contrib/auth/templates
/testbed/django/contrib/auth/templates/auth
/testbed/django/contrib/auth/templates/auth/widgets
/testbed/django/contrib/auth/templates/registration
/testbed/django/contrib/contenttypes
/testbed/django/contrib/contenttypes/locale
/testbed/django/contrib/contenttypes/locale/af
/testbed/django/contrib/contenttypes/locale/af/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ar
/testbed/django/contrib/contenttypes/locale/ar/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ast
/testbed/django/contrib/contenttypes/locale/ast/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/az
/testbed/django/contrib/contenttypes/locale/az/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/be
/testbed/django/contrib/contenttypes/locale/be/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/bg
/testbed/django/contrib/contenttypes/locale/bg/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/bn
/testbed/django/contrib/contenttypes/locale/bn/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/br
/testbed/django/contrib/contenttypes/locale/br/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/bs
/testbed/django/contrib/contenttypes/locale/bs/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ca
/testbed/django/contrib/contenttypes/locale/ca/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/cs
/testbed/django/contrib/contenttypes/locale/cs/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/cy
/testbed/django/contrib/contenttypes/locale/cy/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/da
/testbed/django/contrib/contenttypes/locale/da/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/de
/testbed/django/contrib/contenttypes/locale/de/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/dsb
/testbed/django/contrib/contenttypes/locale/dsb/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/el
/testbed/django/contrib/contenttypes/locale/el/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/en
/testbed/django/contrib/contenttypes/locale/en/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/en_AU
/testbed/django/contrib/contenttypes/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/en_GB
/testbed/django/contrib/contenttypes/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/eo
/testbed/django/contrib/contenttypes/locale/eo/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/es
/testbed/django/contrib/contenttypes/locale/es/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/es_AR
/testbed/django/contrib/contenttypes/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/es_CO
/testbed/django/contrib/contenttypes/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/es_MX
/testbed/django/contrib/contenttypes/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/es_VE
/testbed/django/contrib/contenttypes/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/et
/testbed/django/contrib/contenttypes/locale/et/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/eu
/testbed/django/contrib/contenttypes/locale/eu/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/fa
/testbed/django/contrib/contenttypes/locale/fa/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/fi
/testbed/django/contrib/contenttypes/locale/fi/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/fr
/testbed/django/contrib/contenttypes/locale/fr/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/fy
/testbed/django/contrib/contenttypes/locale/fy/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ga
/testbed/django/contrib/contenttypes/locale/ga/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/gd
/testbed/django/contrib/contenttypes/locale/gd/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/gl
/testbed/django/contrib/contenttypes/locale/gl/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/he
/testbed/django/contrib/contenttypes/locale/he/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/hi
/testbed/django/contrib/contenttypes/locale/hi/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/hr
/testbed/django/contrib/contenttypes/locale/hr/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/hsb
/testbed/django/contrib/contenttypes/locale/hsb/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/hu
/testbed/django/contrib/contenttypes/locale/hu/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/hy
/testbed/django/contrib/contenttypes/locale/hy/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ia
/testbed/django/contrib/contenttypes/locale/ia/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/id
/testbed/django/contrib/contenttypes/locale/id/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/io
/testbed/django/contrib/contenttypes/locale/io/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/is
/testbed/django/contrib/contenttypes/locale/is/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/it
/testbed/django/contrib/contenttypes/locale/it/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ja
/testbed/django/contrib/contenttypes/locale/ja/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ka
/testbed/django/contrib/contenttypes/locale/ka/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/kk
/testbed/django/contrib/contenttypes/locale/kk/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/km
/testbed/django/contrib/contenttypes/locale/km/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/kn
/testbed/django/contrib/contenttypes/locale/kn/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ko
/testbed/django/contrib/contenttypes/locale/ko/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/lb
/testbed/django/contrib/contenttypes/locale/lb/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/lt
/testbed/django/contrib/contenttypes/locale/lt/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/lv
/testbed/django/contrib/contenttypes/locale/lv/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/mk
/testbed/django/contrib/contenttypes/locale/mk/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ml
/testbed/django/contrib/contenttypes/locale/ml/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/mn
/testbed/django/contrib/contenttypes/locale/mn/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/mr
/testbed/django/contrib/contenttypes/locale/mr/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/my
/testbed/django/contrib/contenttypes/locale/my/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/nb
/testbed/django/contrib/contenttypes/locale/nb/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ne
/testbed/django/contrib/contenttypes/locale/ne/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/nl
/testbed/django/contrib/contenttypes/locale/nl/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/nn
/testbed/django/contrib/contenttypes/locale/nn/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/os
/testbed/django/contrib/contenttypes/locale/os/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/pa
/testbed/django/contrib/contenttypes/locale/pa/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/pl
/testbed/django/contrib/contenttypes/locale/pl/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/pt
/testbed/django/contrib/contenttypes/locale/pt/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/pt_BR
/testbed/django/contrib/contenttypes/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ro
/testbed/django/contrib/contenttypes/locale/ro/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ru
/testbed/django/contrib/contenttypes/locale/ru/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sk
/testbed/django/contrib/contenttypes/locale/sk/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sl
/testbed/django/contrib/contenttypes/locale/sl/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sq
/testbed/django/contrib/contenttypes/locale/sq/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sr
/testbed/django/contrib/contenttypes/locale/sr/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sr_Latn
/testbed/django/contrib/contenttypes/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sv
/testbed/django/contrib/contenttypes/locale/sv/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/sw
/testbed/django/contrib/contenttypes/locale/sw/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ta
/testbed/django/contrib/contenttypes/locale/ta/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/te
/testbed/django/contrib/contenttypes/locale/te/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/th
/testbed/django/contrib/contenttypes/locale/th/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/tr
/testbed/django/contrib/contenttypes/locale/tr/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/tt
/testbed/django/contrib/contenttypes/locale/tt/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/udm
/testbed/django/contrib/contenttypes/locale/udm/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/uk
/testbed/django/contrib/contenttypes/locale/uk/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/ur
/testbed/django/contrib/contenttypes/locale/ur/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/vi
/testbed/django/contrib/contenttypes/locale/vi/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/zh_Hans
/testbed/django/contrib/contenttypes/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/contenttypes/locale/zh_Hant
/testbed/django/contrib/contenttypes/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/contenttypes/management
/testbed/django/contrib/contenttypes/management/commands
/testbed/django/contrib/contenttypes/migrations
/testbed/django/contrib/flatpages
/testbed/django/contrib/flatpages/locale
/testbed/django/contrib/flatpages/locale/af
/testbed/django/contrib/flatpages/locale/af/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ar
/testbed/django/contrib/flatpages/locale/ar/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ast
/testbed/django/contrib/flatpages/locale/ast/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/az
/testbed/django/contrib/flatpages/locale/az/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/be
/testbed/django/contrib/flatpages/locale/be/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/bg
/testbed/django/contrib/flatpages/locale/bg/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/bn
/testbed/django/contrib/flatpages/locale/bn/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/br
/testbed/django/contrib/flatpages/locale/br/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/bs
/testbed/django/contrib/flatpages/locale/bs/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ca
/testbed/django/contrib/flatpages/locale/ca/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/cs
/testbed/django/contrib/flatpages/locale/cs/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/cy
/testbed/django/contrib/flatpages/locale/cy/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/da
/testbed/django/contrib/flatpages/locale/da/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/de
/testbed/django/contrib/flatpages/locale/de/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/dsb
/testbed/django/contrib/flatpages/locale/dsb/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/el
/testbed/django/contrib/flatpages/locale/el/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/en
/testbed/django/contrib/flatpages/locale/en/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/en_AU
/testbed/django/contrib/flatpages/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/en_GB
/testbed/django/contrib/flatpages/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/eo
/testbed/django/contrib/flatpages/locale/eo/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/es
/testbed/django/contrib/flatpages/locale/es/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/es_AR
/testbed/django/contrib/flatpages/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/es_CO
/testbed/django/contrib/flatpages/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/es_MX
/testbed/django/contrib/flatpages/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/es_VE
/testbed/django/contrib/flatpages/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/et
/testbed/django/contrib/flatpages/locale/et/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/eu
/testbed/django/contrib/flatpages/locale/eu/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/fa
/testbed/django/contrib/flatpages/locale/fa/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/fi
/testbed/django/contrib/flatpages/locale/fi/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/fr
/testbed/django/contrib/flatpages/locale/fr/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/fy
/testbed/django/contrib/flatpages/locale/fy/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ga
/testbed/django/contrib/flatpages/locale/ga/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/gd
/testbed/django/contrib/flatpages/locale/gd/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/gl
/testbed/django/contrib/flatpages/locale/gl/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/he
/testbed/django/contrib/flatpages/locale/he/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/hi
/testbed/django/contrib/flatpages/locale/hi/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/hr
/testbed/django/contrib/flatpages/locale/hr/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/hsb
/testbed/django/contrib/flatpages/locale/hsb/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/hu
/testbed/django/contrib/flatpages/locale/hu/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/hy
/testbed/django/contrib/flatpages/locale/hy/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ia
/testbed/django/contrib/flatpages/locale/ia/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/id
/testbed/django/contrib/flatpages/locale/id/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/io
/testbed/django/contrib/flatpages/locale/io/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/is
/testbed/django/contrib/flatpages/locale/is/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/it
/testbed/django/contrib/flatpages/locale/it/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ja
/testbed/django/contrib/flatpages/locale/ja/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ka
/testbed/django/contrib/flatpages/locale/ka/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/kk
/testbed/django/contrib/flatpages/locale/kk/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/km
/testbed/django/contrib/flatpages/locale/km/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/kn
/testbed/django/contrib/flatpages/locale/kn/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ko
/testbed/django/contrib/flatpages/locale/ko/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/lb
/testbed/django/contrib/flatpages/locale/lb/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/lt
/testbed/django/contrib/flatpages/locale/lt/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/lv
/testbed/django/contrib/flatpages/locale/lv/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/mk
/testbed/django/contrib/flatpages/locale/mk/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ml
/testbed/django/contrib/flatpages/locale/ml/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/mn
/testbed/django/contrib/flatpages/locale/mn/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/mr
/testbed/django/contrib/flatpages/locale/mr/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/my
/testbed/django/contrib/flatpages/locale/my/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/nb
/testbed/django/contrib/flatpages/locale/nb/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ne
/testbed/django/contrib/flatpages/locale/ne/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/nl
/testbed/django/contrib/flatpages/locale/nl/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/nn
/testbed/django/contrib/flatpages/locale/nn/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/os
/testbed/django/contrib/flatpages/locale/os/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/pa
/testbed/django/contrib/flatpages/locale/pa/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/pl
/testbed/django/contrib/flatpages/locale/pl/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/pt
/testbed/django/contrib/flatpages/locale/pt/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/pt_BR
/testbed/django/contrib/flatpages/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ro
/testbed/django/contrib/flatpages/locale/ro/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ru
/testbed/django/contrib/flatpages/locale/ru/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sk
/testbed/django/contrib/flatpages/locale/sk/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sl
/testbed/django/contrib/flatpages/locale/sl/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sq
/testbed/django/contrib/flatpages/locale/sq/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sr
/testbed/django/contrib/flatpages/locale/sr/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sr_Latn
/testbed/django/contrib/flatpages/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sv
/testbed/django/contrib/flatpages/locale/sv/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/sw
/testbed/django/contrib/flatpages/locale/sw/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ta
/testbed/django/contrib/flatpages/locale/ta/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/te
/testbed/django/contrib/flatpages/locale/te/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/th
/testbed/django/contrib/flatpages/locale/th/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/tr
/testbed/django/contrib/flatpages/locale/tr/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/tt
/testbed/django/contrib/flatpages/locale/tt/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/udm
/testbed/django/contrib/flatpages/locale/udm/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/uk
/testbed/django/contrib/flatpages/locale/uk/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/ur
/testbed/django/contrib/flatpages/locale/ur/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/vi
/testbed/django/contrib/flatpages/locale/vi/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/zh_Hans
/testbed/django/contrib/flatpages/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/flatpages/locale/zh_Hant
/testbed/django/contrib/flatpages/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/flatpages/migrations
/testbed/django/contrib/flatpages/templatetags
/testbed/django/contrib/gis
/testbed/django/contrib/gis/admin
/testbed/django/contrib/gis/db
/testbed/django/contrib/gis/db/backends
/testbed/django/contrib/gis/db/backends/base
/testbed/django/contrib/gis/db/backends/mysql
/testbed/django/contrib/gis/db/backends/oracle
/testbed/django/contrib/gis/db/backends/postgis
/testbed/django/contrib/gis/db/backends/spatialite
/testbed/django/contrib/gis/db/models
/testbed/django/contrib/gis/db/models/sql
/testbed/django/contrib/gis/forms
/testbed/django/contrib/gis/gdal
/testbed/django/contrib/gis/gdal/prototypes
/testbed/django/contrib/gis/gdal/raster
/testbed/django/contrib/gis/geoip2
/testbed/django/contrib/gis/geos
/testbed/django/contrib/gis/geos/prototypes
/testbed/django/contrib/gis/locale
/testbed/django/contrib/gis/locale/af
/testbed/django/contrib/gis/locale/af/LC_MESSAGES
/testbed/django/contrib/gis/locale/ar
/testbed/django/contrib/gis/locale/ar/LC_MESSAGES
/testbed/django/contrib/gis/locale/ast
/testbed/django/contrib/gis/locale/ast/LC_MESSAGES
/testbed/django/contrib/gis/locale/az
/testbed/django/contrib/gis/locale/az/LC_MESSAGES
/testbed/django/contrib/gis/locale/be
/testbed/django/contrib/gis/locale/be/LC_MESSAGES
/testbed/django/contrib/gis/locale/bg
/testbed/django/contrib/gis/locale/bg/LC_MESSAGES
/testbed/django/contrib/gis/locale/bn
/testbed/django/contrib/gis/locale/bn/LC_MESSAGES
/testbed/django/contrib/gis/locale/br
/testbed/django/contrib/gis/locale/br/LC_MESSAGES
/testbed/django/contrib/gis/locale/bs
/testbed/django/contrib/gis/locale/bs/LC_MESSAGES
/testbed/django/contrib/gis/locale/ca
/testbed/django/contrib/gis/locale/ca/LC_MESSAGES
/testbed/django/contrib/gis/locale/cs
/testbed/django/contrib/gis/locale/cs/LC_MESSAGES
/testbed/django/contrib/gis/locale/cy
/testbed/django/contrib/gis/locale/cy/LC_MESSAGES
/testbed/django/contrib/gis/locale/da
/testbed/django/contrib/gis/locale/da/LC_MESSAGES
/testbed/django/contrib/gis/locale/de
/testbed/django/contrib/gis/locale/de/LC_MESSAGES
/testbed/django/contrib/gis/locale/dsb
/testbed/django/contrib/gis/locale/dsb/LC_MESSAGES
/testbed/django/contrib/gis/locale/el
/testbed/django/contrib/gis/locale/el/LC_MESSAGES
/testbed/django/contrib/gis/locale/en
/testbed/django/contrib/gis/locale/en/LC_MESSAGES
/testbed/django/contrib/gis/locale/en_AU
/testbed/django/contrib/gis/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/gis/locale/en_GB
/testbed/django/contrib/gis/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/gis/locale/eo
/testbed/django/contrib/gis/locale/eo/LC_MESSAGES
/testbed/django/contrib/gis/locale/es
/testbed/django/contrib/gis/locale/es/LC_MESSAGES
/testbed/django/contrib/gis/locale/es_AR
/testbed/django/contrib/gis/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/gis/locale/es_CO
/testbed/django/contrib/gis/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/gis/locale/es_MX
/testbed/django/contrib/gis/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/gis/locale/es_VE
/testbed/django/contrib/gis/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/gis/locale/et
/testbed/django/contrib/gis/locale/et/LC_MESSAGES
/testbed/django/contrib/gis/locale/eu
/testbed/django/contrib/gis/locale/eu/LC_MESSAGES
/testbed/django/contrib/gis/locale/fa
/testbed/django/contrib/gis/locale/fa/LC_MESSAGES
/testbed/django/contrib/gis/locale/fi
/testbed/django/contrib/gis/locale/fi/LC_MESSAGES
/testbed/django/contrib/gis/locale/fr
/testbed/django/contrib/gis/locale/fr/LC_MESSAGES
/testbed/django/contrib/gis/locale/fy
/testbed/django/contrib/gis/locale/fy/LC_MESSAGES
/testbed/django/contrib/gis/locale/ga
/testbed/django/contrib/gis/locale/ga/LC_MESSAGES
/testbed/django/contrib/gis/locale/gd
/testbed/django/contrib/gis/locale/gd/LC_MESSAGES
/testbed/django/contrib/gis/locale/gl
/testbed/django/contrib/gis/locale/gl/LC_MESSAGES
/testbed/django/contrib/gis/locale/he
/testbed/django/contrib/gis/locale/he/LC_MESSAGES
/testbed/django/contrib/gis/locale/hi
/testbed/django/contrib/gis/locale/hi/LC_MESSAGES
/testbed/django/contrib/gis/locale/hr
/testbed/django/contrib/gis/locale/hr/LC_MESSAGES
/testbed/django/contrib/gis/locale/hsb
/testbed/django/contrib/gis/locale/hsb/LC_MESSAGES
/testbed/django/contrib/gis/locale/hu
/testbed/django/contrib/gis/locale/hu/LC_MESSAGES
/testbed/django/contrib/gis/locale/hy
/testbed/django/contrib/gis/locale/hy/LC_MESSAGES
/testbed/django/contrib/gis/locale/ia
/testbed/django/contrib/gis/locale/ia/LC_MESSAGES
/testbed/django/contrib/gis/locale/id
/testbed/django/contrib/gis/locale/id/LC_MESSAGES
/testbed/django/contrib/gis/locale/io
/testbed/django/contrib/gis/locale/io/LC_MESSAGES
/testbed/django/contrib/gis/locale/is
/testbed/django/contrib/gis/locale/is/LC_MESSAGES
/testbed/django/contrib/gis/locale/it
/testbed/django/contrib/gis/locale/it/LC_MESSAGES
/testbed/django/contrib/gis/locale/ja
/testbed/django/contrib/gis/locale/ja/LC_MESSAGES
/testbed/django/contrib/gis/locale/ka
/testbed/django/contrib/gis/locale/ka/LC_MESSAGES
/testbed/django/contrib/gis/locale/kk
/testbed/django/contrib/gis/locale/kk/LC_MESSAGES
/testbed/django/contrib/gis/locale/km
/testbed/django/contrib/gis/locale/km/LC_MESSAGES
/testbed/django/contrib/gis/locale/kn
/testbed/django/contrib/gis/locale/kn/LC_MESSAGES
/testbed/django/contrib/gis/locale/ko
/testbed/django/contrib/gis/locale/ko/LC_MESSAGES
/testbed/django/contrib/gis/locale/lb
/testbed/django/contrib/gis/locale/lb/LC_MESSAGES
/testbed/django/contrib/gis/locale/lt
/testbed/django/contrib/gis/locale/lt/LC_MESSAGES
/testbed/django/contrib/gis/locale/lv
/testbed/django/contrib/gis/locale/lv/LC_MESSAGES
/testbed/django/contrib/gis/locale/mk
/testbed/django/contrib/gis/locale/mk/LC_MESSAGES
/testbed/django/contrib/gis/locale/ml
/testbed/django/contrib/gis/locale/ml/LC_MESSAGES
/testbed/django/contrib/gis/locale/mn
/testbed/django/contrib/gis/locale/mn/LC_MESSAGES
/testbed/django/contrib/gis/locale/mr
/testbed/django/contrib/gis/locale/mr/LC_MESSAGES
/testbed/django/contrib/gis/locale/my
/testbed/django/contrib/gis/locale/my/LC_MESSAGES
/testbed/django/contrib/gis/locale/nb
/testbed/django/contrib/gis/locale/nb/LC_MESSAGES
/testbed/django/contrib/gis/locale/ne
/testbed/django/contrib/gis/locale/ne/LC_MESSAGES
/testbed/django/contrib/gis/locale/nl
/testbed/django/contrib/gis/locale/nl/LC_MESSAGES
/testbed/django/contrib/gis/locale/nn
/testbed/django/contrib/gis/locale/nn/LC_MESSAGES
/testbed/django/contrib/gis/locale/os
/testbed/django/contrib/gis/locale/os/LC_MESSAGES
/testbed/django/contrib/gis/locale/pa
/testbed/django/contrib/gis/locale/pa/LC_MESSAGES
/testbed/django/contrib/gis/locale/pl
/testbed/django/contrib/gis/locale/pl/LC_MESSAGES
/testbed/django/contrib/gis/locale/pt
/testbed/django/contrib/gis/locale/pt/LC_MESSAGES
/testbed/django/contrib/gis/locale/pt_BR
/testbed/django/contrib/gis/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/gis/locale/ro
/testbed/django/contrib/gis/locale/ro/LC_MESSAGES
/testbed/django/contrib/gis/locale/ru
/testbed/django/contrib/gis/locale/ru/LC_MESSAGES
/testbed/django/contrib/gis/locale/sk
/testbed/django/contrib/gis/locale/sk/LC_MESSAGES
/testbed/django/contrib/gis/locale/sl
/testbed/django/contrib/gis/locale/sl/LC_MESSAGES
/testbed/django/contrib/gis/locale/sq
/testbed/django/contrib/gis/locale/sq/LC_MESSAGES
/testbed/django/contrib/gis/locale/sr
/testbed/django/contrib/gis/locale/sr/LC_MESSAGES
/testbed/django/contrib/gis/locale/sr_Latn
/testbed/django/contrib/gis/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/gis/locale/sv
/testbed/django/contrib/gis/locale/sv/LC_MESSAGES
/testbed/django/contrib/gis/locale/sw
/testbed/django/contrib/gis/locale/sw/LC_MESSAGES
/testbed/django/contrib/gis/locale/ta
/testbed/django/contrib/gis/locale/ta/LC_MESSAGES
/testbed/django/contrib/gis/locale/te
/testbed/django/contrib/gis/locale/te/LC_MESSAGES
/testbed/django/contrib/gis/locale/th
/testbed/django/contrib/gis/locale/th/LC_MESSAGES
/testbed/django/contrib/gis/locale/tr
/testbed/django/contrib/gis/locale/tr/LC_MESSAGES
/testbed/django/contrib/gis/locale/tt
/testbed/django/contrib/gis/locale/tt/LC_MESSAGES
/testbed/django/contrib/gis/locale/udm
/testbed/django/contrib/gis/locale/udm/LC_MESSAGES
/testbed/django/contrib/gis/locale/uk
/testbed/django/contrib/gis/locale/uk/LC_MESSAGES
/testbed/django/contrib/gis/locale/ur
/testbed/django/contrib/gis/locale/ur/LC_MESSAGES
/testbed/django/contrib/gis/locale/vi
/testbed/django/contrib/gis/locale/vi/LC_MESSAGES
/testbed/django/contrib/gis/locale/zh_Hans
/testbed/django/contrib/gis/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/gis/locale/zh_Hant
/testbed/django/contrib/gis/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/gis/management
/testbed/django/contrib/gis/management/commands
/testbed/django/contrib/gis/serializers
/testbed/django/contrib/gis/sitemaps
/testbed/django/contrib/gis/static
/testbed/django/contrib/gis/static/gis
/testbed/django/contrib/gis/static/gis/css
/testbed/django/contrib/gis/static/gis/img
/testbed/django/contrib/gis/static/gis/js
/testbed/django/contrib/gis/templates
/testbed/django/contrib/gis/templates/gis
/testbed/django/contrib/gis/templates/gis/admin
/testbed/django/contrib/gis/templates/gis/kml
/testbed/django/contrib/gis/utils
/testbed/django/contrib/humanize
/testbed/django/contrib/humanize/locale
/testbed/django/contrib/humanize/locale/af
/testbed/django/contrib/humanize/locale/af/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ar
/testbed/django/contrib/humanize/locale/ar/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ast
/testbed/django/contrib/humanize/locale/ast/LC_MESSAGES
/testbed/django/contrib/humanize/locale/az
/testbed/django/contrib/humanize/locale/az/LC_MESSAGES
/testbed/django/contrib/humanize/locale/be
/testbed/django/contrib/humanize/locale/be/LC_MESSAGES
/testbed/django/contrib/humanize/locale/bg
/testbed/django/contrib/humanize/locale/bg/LC_MESSAGES
/testbed/django/contrib/humanize/locale/bn
/testbed/django/contrib/humanize/locale/bn/LC_MESSAGES
/testbed/django/contrib/humanize/locale/br
/testbed/django/contrib/humanize/locale/br/LC_MESSAGES
/testbed/django/contrib/humanize/locale/bs
/testbed/django/contrib/humanize/locale/bs/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ca
/testbed/django/contrib/humanize/locale/ca/LC_MESSAGES
/testbed/django/contrib/humanize/locale/cs
/testbed/django/contrib/humanize/locale/cs/LC_MESSAGES
/testbed/django/contrib/humanize/locale/cy
/testbed/django/contrib/humanize/locale/cy/LC_MESSAGES
/testbed/django/contrib/humanize/locale/da
/testbed/django/contrib/humanize/locale/da/LC_MESSAGES
/testbed/django/contrib/humanize/locale/de
/testbed/django/contrib/humanize/locale/de/LC_MESSAGES
/testbed/django/contrib/humanize/locale/dsb
/testbed/django/contrib/humanize/locale/dsb/LC_MESSAGES
/testbed/django/contrib/humanize/locale/el
/testbed/django/contrib/humanize/locale/el/LC_MESSAGES
/testbed/django/contrib/humanize/locale/en
/testbed/django/contrib/humanize/locale/en/LC_MESSAGES
/testbed/django/contrib/humanize/locale/en_AU
/testbed/django/contrib/humanize/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/humanize/locale/en_GB
/testbed/django/contrib/humanize/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/humanize/locale/eo
/testbed/django/contrib/humanize/locale/eo/LC_MESSAGES
/testbed/django/contrib/humanize/locale/es
/testbed/django/contrib/humanize/locale/es/LC_MESSAGES
/testbed/django/contrib/humanize/locale/es_AR
/testbed/django/contrib/humanize/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/humanize/locale/es_CO
/testbed/django/contrib/humanize/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/humanize/locale/es_MX
/testbed/django/contrib/humanize/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/humanize/locale/es_VE
/testbed/django/contrib/humanize/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/humanize/locale/et
/testbed/django/contrib/humanize/locale/et/LC_MESSAGES
/testbed/django/contrib/humanize/locale/eu
/testbed/django/contrib/humanize/locale/eu/LC_MESSAGES
/testbed/django/contrib/humanize/locale/fa
/testbed/django/contrib/humanize/locale/fa/LC_MESSAGES
/testbed/django/contrib/humanize/locale/fi
/testbed/django/contrib/humanize/locale/fi/LC_MESSAGES
/testbed/django/contrib/humanize/locale/fr
/testbed/django/contrib/humanize/locale/fr/LC_MESSAGES
/testbed/django/contrib/humanize/locale/fy
/testbed/django/contrib/humanize/locale/fy/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ga
/testbed/django/contrib/humanize/locale/ga/LC_MESSAGES
/testbed/django/contrib/humanize/locale/gd
/testbed/django/contrib/humanize/locale/gd/LC_MESSAGES
/testbed/django/contrib/humanize/locale/gl
/testbed/django/contrib/humanize/locale/gl/LC_MESSAGES
/testbed/django/contrib/humanize/locale/he
/testbed/django/contrib/humanize/locale/he/LC_MESSAGES
/testbed/django/contrib/humanize/locale/hi
/testbed/django/contrib/humanize/locale/hi/LC_MESSAGES
/testbed/django/contrib/humanize/locale/hr
/testbed/django/contrib/humanize/locale/hr/LC_MESSAGES
/testbed/django/contrib/humanize/locale/hsb
/testbed/django/contrib/humanize/locale/hsb/LC_MESSAGES
/testbed/django/contrib/humanize/locale/hu
/testbed/django/contrib/humanize/locale/hu/LC_MESSAGES
/testbed/django/contrib/humanize/locale/hy
/testbed/django/contrib/humanize/locale/hy/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ia
/testbed/django/contrib/humanize/locale/ia/LC_MESSAGES
/testbed/django/contrib/humanize/locale/id
/testbed/django/contrib/humanize/locale/id/LC_MESSAGES
/testbed/django/contrib/humanize/locale/io
/testbed/django/contrib/humanize/locale/io/LC_MESSAGES
/testbed/django/contrib/humanize/locale/is
/testbed/django/contrib/humanize/locale/is/LC_MESSAGES
/testbed/django/contrib/humanize/locale/it
/testbed/django/contrib/humanize/locale/it/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ja
/testbed/django/contrib/humanize/locale/ja/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ka
/testbed/django/contrib/humanize/locale/ka/LC_MESSAGES
/testbed/django/contrib/humanize/locale/kk
/testbed/django/contrib/humanize/locale/kk/LC_MESSAGES
/testbed/django/contrib/humanize/locale/km
/testbed/django/contrib/humanize/locale/km/LC_MESSAGES
/testbed/django/contrib/humanize/locale/kn
/testbed/django/contrib/humanize/locale/kn/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ko
/testbed/django/contrib/humanize/locale/ko/LC_MESSAGES
/testbed/django/contrib/humanize/locale/lb
/testbed/django/contrib/humanize/locale/lb/LC_MESSAGES
/testbed/django/contrib/humanize/locale/lt
/testbed/django/contrib/humanize/locale/lt/LC_MESSAGES
/testbed/django/contrib/humanize/locale/lv
/testbed/django/contrib/humanize/locale/lv/LC_MESSAGES
/testbed/django/contrib/humanize/locale/mk
/testbed/django/contrib/humanize/locale/mk/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ml
/testbed/django/contrib/humanize/locale/ml/LC_MESSAGES
/testbed/django/contrib/humanize/locale/mn
/testbed/django/contrib/humanize/locale/mn/LC_MESSAGES
/testbed/django/contrib/humanize/locale/mr
/testbed/django/contrib/humanize/locale/mr/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ms
/testbed/django/contrib/humanize/locale/ms/LC_MESSAGES
/testbed/django/contrib/humanize/locale/my
/testbed/django/contrib/humanize/locale/my/LC_MESSAGES
/testbed/django/contrib/humanize/locale/nb
/testbed/django/contrib/humanize/locale/nb/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ne
/testbed/django/contrib/humanize/locale/ne/LC_MESSAGES
/testbed/django/contrib/humanize/locale/nl
/testbed/django/contrib/humanize/locale/nl/LC_MESSAGES
/testbed/django/contrib/humanize/locale/nn
/testbed/django/contrib/humanize/locale/nn/LC_MESSAGES
/testbed/django/contrib/humanize/locale/os
/testbed/django/contrib/humanize/locale/os/LC_MESSAGES
/testbed/django/contrib/humanize/locale/pa
/testbed/django/contrib/humanize/locale/pa/LC_MESSAGES
/testbed/django/contrib/humanize/locale/pl
/testbed/django/contrib/humanize/locale/pl/LC_MESSAGES
/testbed/django/contrib/humanize/locale/pt
/testbed/django/contrib/humanize/locale/pt/LC_MESSAGES
/testbed/django/contrib/humanize/locale/pt_BR
/testbed/django/contrib/humanize/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ro
/testbed/django/contrib/humanize/locale/ro/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ru
/testbed/django/contrib/humanize/locale/ru/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sk
/testbed/django/contrib/humanize/locale/sk/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sl
/testbed/django/contrib/humanize/locale/sl/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sq
/testbed/django/contrib/humanize/locale/sq/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sr
/testbed/django/contrib/humanize/locale/sr/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sr_Latn
/testbed/django/contrib/humanize/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sv
/testbed/django/contrib/humanize/locale/sv/LC_MESSAGES
/testbed/django/contrib/humanize/locale/sw
/testbed/django/contrib/humanize/locale/sw/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ta
/testbed/django/contrib/humanize/locale/ta/LC_MESSAGES
/testbed/django/contrib/humanize/locale/te
/testbed/django/contrib/humanize/locale/te/LC_MESSAGES
/testbed/django/contrib/humanize/locale/th
/testbed/django/contrib/humanize/locale/th/LC_MESSAGES
/testbed/django/contrib/humanize/locale/tr
/testbed/django/contrib/humanize/locale/tr/LC_MESSAGES
/testbed/django/contrib/humanize/locale/tt
/testbed/django/contrib/humanize/locale/tt/LC_MESSAGES
/testbed/django/contrib/humanize/locale/udm
/testbed/django/contrib/humanize/locale/udm/LC_MESSAGES
/testbed/django/contrib/humanize/locale/uk
/testbed/django/contrib/humanize/locale/uk/LC_MESSAGES
/testbed/django/contrib/humanize/locale/ur
/testbed/django/contrib/humanize/locale/ur/LC_MESSAGES
/testbed/django/contrib/humanize/locale/vi
/testbed/django/contrib/humanize/locale/vi/LC_MESSAGES
/testbed/django/contrib/humanize/locale/zh_Hans
/testbed/django/contrib/humanize/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/humanize/locale/zh_Hant
/testbed/django/contrib/humanize/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/humanize/templatetags
/testbed/django/contrib/messages
/testbed/django/contrib/messages/storage
/testbed/django/contrib/postgres
/testbed/django/contrib/postgres/aggregates
/testbed/django/contrib/postgres/fields
/testbed/django/contrib/postgres/forms
/testbed/django/contrib/postgres/jinja2
/testbed/django/contrib/postgres/jinja2/postgres
/testbed/django/contrib/postgres/jinja2/postgres/widgets
/testbed/django/contrib/postgres/locale
/testbed/django/contrib/postgres/locale/af
/testbed/django/contrib/postgres/locale/af/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ar
/testbed/django/contrib/postgres/locale/ar/LC_MESSAGES
/testbed/django/contrib/postgres/locale/az
/testbed/django/contrib/postgres/locale/az/LC_MESSAGES
/testbed/django/contrib/postgres/locale/be
/testbed/django/contrib/postgres/locale/be/LC_MESSAGES
/testbed/django/contrib/postgres/locale/bg
/testbed/django/contrib/postgres/locale/bg/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ca
/testbed/django/contrib/postgres/locale/ca/LC_MESSAGES
/testbed/django/contrib/postgres/locale/cs
/testbed/django/contrib/postgres/locale/cs/LC_MESSAGES
/testbed/django/contrib/postgres/locale/da
/testbed/django/contrib/postgres/locale/da/LC_MESSAGES
/testbed/django/contrib/postgres/locale/de
/testbed/django/contrib/postgres/locale/de/LC_MESSAGES
/testbed/django/contrib/postgres/locale/dsb
/testbed/django/contrib/postgres/locale/dsb/LC_MESSAGES
/testbed/django/contrib/postgres/locale/el
/testbed/django/contrib/postgres/locale/el/LC_MESSAGES
/testbed/django/contrib/postgres/locale/en
/testbed/django/contrib/postgres/locale/en/LC_MESSAGES
/testbed/django/contrib/postgres/locale/eo
/testbed/django/contrib/postgres/locale/eo/LC_MESSAGES
/testbed/django/contrib/postgres/locale/es
/testbed/django/contrib/postgres/locale/es/LC_MESSAGES
/testbed/django/contrib/postgres/locale/es_AR
/testbed/django/contrib/postgres/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/postgres/locale/es_CO
/testbed/django/contrib/postgres/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/postgres/locale/es_MX
/testbed/django/contrib/postgres/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/postgres/locale/et
/testbed/django/contrib/postgres/locale/et/LC_MESSAGES
/testbed/django/contrib/postgres/locale/eu
/testbed/django/contrib/postgres/locale/eu/LC_MESSAGES
/testbed/django/contrib/postgres/locale/fa
/testbed/django/contrib/postgres/locale/fa/LC_MESSAGES
/testbed/django/contrib/postgres/locale/fi
/testbed/django/contrib/postgres/locale/fi/LC_MESSAGES
/testbed/django/contrib/postgres/locale/fr
/testbed/django/contrib/postgres/locale/fr/LC_MESSAGES
/testbed/django/contrib/postgres/locale/gd
/testbed/django/contrib/postgres/locale/gd/LC_MESSAGES
/testbed/django/contrib/postgres/locale/gl
/testbed/django/contrib/postgres/locale/gl/LC_MESSAGES
/testbed/django/contrib/postgres/locale/he
/testbed/django/contrib/postgres/locale/he/LC_MESSAGES
/testbed/django/contrib/postgres/locale/hr
/testbed/django/contrib/postgres/locale/hr/LC_MESSAGES
/testbed/django/contrib/postgres/locale/hsb
/testbed/django/contrib/postgres/locale/hsb/LC_MESSAGES
/testbed/django/contrib/postgres/locale/hu
/testbed/django/contrib/postgres/locale/hu/LC_MESSAGES
/testbed/django/contrib/postgres/locale/hy
/testbed/django/contrib/postgres/locale/hy/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ia
/testbed/django/contrib/postgres/locale/ia/LC_MESSAGES
/testbed/django/contrib/postgres/locale/id
/testbed/django/contrib/postgres/locale/id/LC_MESSAGES
/testbed/django/contrib/postgres/locale/is
/testbed/django/contrib/postgres/locale/is/LC_MESSAGES
/testbed/django/contrib/postgres/locale/it
/testbed/django/contrib/postgres/locale/it/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ja
/testbed/django/contrib/postgres/locale/ja/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ka
/testbed/django/contrib/postgres/locale/ka/LC_MESSAGES
/testbed/django/contrib/postgres/locale/kk
/testbed/django/contrib/postgres/locale/kk/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ko
/testbed/django/contrib/postgres/locale/ko/LC_MESSAGES
/testbed/django/contrib/postgres/locale/lt
/testbed/django/contrib/postgres/locale/lt/LC_MESSAGES
/testbed/django/contrib/postgres/locale/lv
/testbed/django/contrib/postgres/locale/lv/LC_MESSAGES
/testbed/django/contrib/postgres/locale/mk
/testbed/django/contrib/postgres/locale/mk/LC_MESSAGES
/testbed/django/contrib/postgres/locale/mn
/testbed/django/contrib/postgres/locale/mn/LC_MESSAGES
/testbed/django/contrib/postgres/locale/nb
/testbed/django/contrib/postgres/locale/nb/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ne
/testbed/django/contrib/postgres/locale/ne/LC_MESSAGES
/testbed/django/contrib/postgres/locale/nl
/testbed/django/contrib/postgres/locale/nl/LC_MESSAGES
/testbed/django/contrib/postgres/locale/pl
/testbed/django/contrib/postgres/locale/pl/LC_MESSAGES
/testbed/django/contrib/postgres/locale/pt
/testbed/django/contrib/postgres/locale/pt/LC_MESSAGES
/testbed/django/contrib/postgres/locale/pt_BR
/testbed/django/contrib/postgres/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ro
/testbed/django/contrib/postgres/locale/ro/LC_MESSAGES
/testbed/django/contrib/postgres/locale/ru
/testbed/django/contrib/postgres/locale/ru/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sk
/testbed/django/contrib/postgres/locale/sk/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sl
/testbed/django/contrib/postgres/locale/sl/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sq
/testbed/django/contrib/postgres/locale/sq/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sr
/testbed/django/contrib/postgres/locale/sr/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sr_Latn
/testbed/django/contrib/postgres/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/postgres/locale/sv
/testbed/django/contrib/postgres/locale/sv/LC_MESSAGES
/testbed/django/contrib/postgres/locale/tr
/testbed/django/contrib/postgres/locale/tr/LC_MESSAGES
/testbed/django/contrib/postgres/locale/uk
/testbed/django/contrib/postgres/locale/uk/LC_MESSAGES
/testbed/django/contrib/postgres/locale/zh_Hans
/testbed/django/contrib/postgres/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/postgres/locale/zh_Hant
/testbed/django/contrib/postgres/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/postgres/templates
/testbed/django/contrib/postgres/templates/postgres
/testbed/django/contrib/postgres/templates/postgres/widgets
/testbed/django/contrib/redirects
/testbed/django/contrib/redirects/locale
/testbed/django/contrib/redirects/locale/af
/testbed/django/contrib/redirects/locale/af/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ar
/testbed/django/contrib/redirects/locale/ar/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ast
/testbed/django/contrib/redirects/locale/ast/LC_MESSAGES
/testbed/django/contrib/redirects/locale/az
/testbed/django/contrib/redirects/locale/az/LC_MESSAGES
/testbed/django/contrib/redirects/locale/be
/testbed/django/contrib/redirects/locale/be/LC_MESSAGES
/testbed/django/contrib/redirects/locale/bg
/testbed/django/contrib/redirects/locale/bg/LC_MESSAGES
/testbed/django/contrib/redirects/locale/bn
/testbed/django/contrib/redirects/locale/bn/LC_MESSAGES
/testbed/django/contrib/redirects/locale/br
/testbed/django/contrib/redirects/locale/br/LC_MESSAGES
/testbed/django/contrib/redirects/locale/bs
/testbed/django/contrib/redirects/locale/bs/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ca
/testbed/django/contrib/redirects/locale/ca/LC_MESSAGES
/testbed/django/contrib/redirects/locale/cs
/testbed/django/contrib/redirects/locale/cs/LC_MESSAGES
/testbed/django/contrib/redirects/locale/cy
/testbed/django/contrib/redirects/locale/cy/LC_MESSAGES
/testbed/django/contrib/redirects/locale/da
/testbed/django/contrib/redirects/locale/da/LC_MESSAGES
/testbed/django/contrib/redirects/locale/de
/testbed/django/contrib/redirects/locale/de/LC_MESSAGES
/testbed/django/contrib/redirects/locale/dsb
/testbed/django/contrib/redirects/locale/dsb/LC_MESSAGES
/testbed/django/contrib/redirects/locale/el
/testbed/django/contrib/redirects/locale/el/LC_MESSAGES
/testbed/django/contrib/redirects/locale/en
/testbed/django/contrib/redirects/locale/en/LC_MESSAGES
/testbed/django/contrib/redirects/locale/en_AU
/testbed/django/contrib/redirects/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/redirects/locale/en_GB
/testbed/django/contrib/redirects/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/redirects/locale/eo
/testbed/django/contrib/redirects/locale/eo/LC_MESSAGES
/testbed/django/contrib/redirects/locale/es
/testbed/django/contrib/redirects/locale/es/LC_MESSAGES
/testbed/django/contrib/redirects/locale/es_AR
/testbed/django/contrib/redirects/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/redirects/locale/es_CO
/testbed/django/contrib/redirects/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/redirects/locale/es_MX
/testbed/django/contrib/redirects/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/redirects/locale/es_VE
/testbed/django/contrib/redirects/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/redirects/locale/et
/testbed/django/contrib/redirects/locale/et/LC_MESSAGES
/testbed/django/contrib/redirects/locale/eu
/testbed/django/contrib/redirects/locale/eu/LC_MESSAGES
/testbed/django/contrib/redirects/locale/fa
/testbed/django/contrib/redirects/locale/fa/LC_MESSAGES
/testbed/django/contrib/redirects/locale/fi
/testbed/django/contrib/redirects/locale/fi/LC_MESSAGES
/testbed/django/contrib/redirects/locale/fr
/testbed/django/contrib/redirects/locale/fr/LC_MESSAGES
/testbed/django/contrib/redirects/locale/fy
/testbed/django/contrib/redirects/locale/fy/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ga
/testbed/django/contrib/redirects/locale/ga/LC_MESSAGES
/testbed/django/contrib/redirects/locale/gd
/testbed/django/contrib/redirects/locale/gd/LC_MESSAGES
/testbed/django/contrib/redirects/locale/gl
/testbed/django/contrib/redirects/locale/gl/LC_MESSAGES
/testbed/django/contrib/redirects/locale/he
/testbed/django/contrib/redirects/locale/he/LC_MESSAGES
/testbed/django/contrib/redirects/locale/hi
/testbed/django/contrib/redirects/locale/hi/LC_MESSAGES
/testbed/django/contrib/redirects/locale/hr
/testbed/django/contrib/redirects/locale/hr/LC_MESSAGES
/testbed/django/contrib/redirects/locale/hsb
/testbed/django/contrib/redirects/locale/hsb/LC_MESSAGES
/testbed/django/contrib/redirects/locale/hu
/testbed/django/contrib/redirects/locale/hu/LC_MESSAGES
/testbed/django/contrib/redirects/locale/hy
/testbed/django/contrib/redirects/locale/hy/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ia
/testbed/django/contrib/redirects/locale/ia/LC_MESSAGES
/testbed/django/contrib/redirects/locale/id
/testbed/django/contrib/redirects/locale/id/LC_MESSAGES
/testbed/django/contrib/redirects/locale/io
/testbed/django/contrib/redirects/locale/io/LC_MESSAGES
/testbed/django/contrib/redirects/locale/is
/testbed/django/contrib/redirects/locale/is/LC_MESSAGES
/testbed/django/contrib/redirects/locale/it
/testbed/django/contrib/redirects/locale/it/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ja
/testbed/django/contrib/redirects/locale/ja/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ka
/testbed/django/contrib/redirects/locale/ka/LC_MESSAGES
/testbed/django/contrib/redirects/locale/kab
/testbed/django/contrib/redirects/locale/kab/LC_MESSAGES
/testbed/django/contrib/redirects/locale/kk
/testbed/django/contrib/redirects/locale/kk/LC_MESSAGES
/testbed/django/contrib/redirects/locale/km
/testbed/django/contrib/redirects/locale/km/LC_MESSAGES
/testbed/django/contrib/redirects/locale/kn
/testbed/django/contrib/redirects/locale/kn/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ko
/testbed/django/contrib/redirects/locale/ko/LC_MESSAGES
/testbed/django/contrib/redirects/locale/lb
/testbed/django/contrib/redirects/locale/lb/LC_MESSAGES
/testbed/django/contrib/redirects/locale/lt
/testbed/django/contrib/redirects/locale/lt/LC_MESSAGES
/testbed/django/contrib/redirects/locale/lv
/testbed/django/contrib/redirects/locale/lv/LC_MESSAGES
/testbed/django/contrib/redirects/locale/mk
/testbed/django/contrib/redirects/locale/mk/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ml
/testbed/django/contrib/redirects/locale/ml/LC_MESSAGES
/testbed/django/contrib/redirects/locale/mn
/testbed/django/contrib/redirects/locale/mn/LC_MESSAGES
/testbed/django/contrib/redirects/locale/mr
/testbed/django/contrib/redirects/locale/mr/LC_MESSAGES
/testbed/django/contrib/redirects/locale/my
/testbed/django/contrib/redirects/locale/my/LC_MESSAGES
/testbed/django/contrib/redirects/locale/nb
/testbed/django/contrib/redirects/locale/nb/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ne
/testbed/django/contrib/redirects/locale/ne/LC_MESSAGES
/testbed/django/contrib/redirects/locale/nl
/testbed/django/contrib/redirects/locale/nl/LC_MESSAGES
/testbed/django/contrib/redirects/locale/nn
/testbed/django/contrib/redirects/locale/nn/LC_MESSAGES
/testbed/django/contrib/redirects/locale/os
/testbed/django/contrib/redirects/locale/os/LC_MESSAGES
/testbed/django/contrib/redirects/locale/pa
/testbed/django/contrib/redirects/locale/pa/LC_MESSAGES
/testbed/django/contrib/redirects/locale/pl
/testbed/django/contrib/redirects/locale/pl/LC_MESSAGES
/testbed/django/contrib/redirects/locale/pt
/testbed/django/contrib/redirects/locale/pt/LC_MESSAGES
/testbed/django/contrib/redirects/locale/pt_BR
/testbed/django/contrib/redirects/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ro
/testbed/django/contrib/redirects/locale/ro/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ru
/testbed/django/contrib/redirects/locale/ru/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sk
/testbed/django/contrib/redirects/locale/sk/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sl
/testbed/django/contrib/redirects/locale/sl/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sq
/testbed/django/contrib/redirects/locale/sq/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sr
/testbed/django/contrib/redirects/locale/sr/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sr_Latn
/testbed/django/contrib/redirects/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sv
/testbed/django/contrib/redirects/locale/sv/LC_MESSAGES
/testbed/django/contrib/redirects/locale/sw
/testbed/django/contrib/redirects/locale/sw/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ta
/testbed/django/contrib/redirects/locale/ta/LC_MESSAGES
/testbed/django/contrib/redirects/locale/te
/testbed/django/contrib/redirects/locale/te/LC_MESSAGES
/testbed/django/contrib/redirects/locale/th
/testbed/django/contrib/redirects/locale/th/LC_MESSAGES
/testbed/django/contrib/redirects/locale/tr
/testbed/django/contrib/redirects/locale/tr/LC_MESSAGES
/testbed/django/contrib/redirects/locale/tt
/testbed/django/contrib/redirects/locale/tt/LC_MESSAGES
/testbed/django/contrib/redirects/locale/udm
/testbed/django/contrib/redirects/locale/udm/LC_MESSAGES
/testbed/django/contrib/redirects/locale/uk
/testbed/django/contrib/redirects/locale/uk/LC_MESSAGES
/testbed/django/contrib/redirects/locale/ur
/testbed/django/contrib/redirects/locale/ur/LC_MESSAGES
/testbed/django/contrib/redirects/locale/uz
/testbed/django/contrib/redirects/locale/uz/LC_MESSAGES
/testbed/django/contrib/redirects/locale/vi
/testbed/django/contrib/redirects/locale/vi/LC_MESSAGES
/testbed/django/contrib/redirects/locale/zh_Hans
/testbed/django/contrib/redirects/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/redirects/locale/zh_Hant
/testbed/django/contrib/redirects/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/redirects/migrations
/testbed/django/contrib/sessions
/testbed/django/contrib/sessions/backends
/testbed/django/contrib/sessions/locale
/testbed/django/contrib/sessions/locale/af
/testbed/django/contrib/sessions/locale/af/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ar
/testbed/django/contrib/sessions/locale/ar/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ast
/testbed/django/contrib/sessions/locale/ast/LC_MESSAGES
/testbed/django/contrib/sessions/locale/az
/testbed/django/contrib/sessions/locale/az/LC_MESSAGES
/testbed/django/contrib/sessions/locale/be
/testbed/django/contrib/sessions/locale/be/LC_MESSAGES
/testbed/django/contrib/sessions/locale/bg
/testbed/django/contrib/sessions/locale/bg/LC_MESSAGES
/testbed/django/contrib/sessions/locale/bn
/testbed/django/contrib/sessions/locale/bn/LC_MESSAGES
/testbed/django/contrib/sessions/locale/br
/testbed/django/contrib/sessions/locale/br/LC_MESSAGES
/testbed/django/contrib/sessions/locale/bs
/testbed/django/contrib/sessions/locale/bs/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ca
/testbed/django/contrib/sessions/locale/ca/LC_MESSAGES
/testbed/django/contrib/sessions/locale/cs
/testbed/django/contrib/sessions/locale/cs/LC_MESSAGES
/testbed/django/contrib/sessions/locale/cy
/testbed/django/contrib/sessions/locale/cy/LC_MESSAGES
/testbed/django/contrib/sessions/locale/da
/testbed/django/contrib/sessions/locale/da/LC_MESSAGES
/testbed/django/contrib/sessions/locale/de
/testbed/django/contrib/sessions/locale/de/LC_MESSAGES
/testbed/django/contrib/sessions/locale/dsb
/testbed/django/contrib/sessions/locale/dsb/LC_MESSAGES
/testbed/django/contrib/sessions/locale/el
/testbed/django/contrib/sessions/locale/el/LC_MESSAGES
/testbed/django/contrib/sessions/locale/en
/testbed/django/contrib/sessions/locale/en/LC_MESSAGES
/testbed/django/contrib/sessions/locale/en_AU
/testbed/django/contrib/sessions/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/sessions/locale/en_GB
/testbed/django/contrib/sessions/locale/en_GB/LC_MESSAGES
/testbed/django/contrib/sessions/locale/eo
/testbed/django/contrib/sessions/locale/eo/LC_MESSAGES
/testbed/django/contrib/sessions/locale/es
/testbed/django/contrib/sessions/locale/es/LC_MESSAGES
/testbed/django/contrib/sessions/locale/es_AR
/testbed/django/contrib/sessions/locale/es_AR/LC_MESSAGES
/testbed/django/contrib/sessions/locale/es_CO
/testbed/django/contrib/sessions/locale/es_CO/LC_MESSAGES
/testbed/django/contrib/sessions/locale/es_MX
/testbed/django/contrib/sessions/locale/es_MX/LC_MESSAGES
/testbed/django/contrib/sessions/locale/es_VE
/testbed/django/contrib/sessions/locale/es_VE/LC_MESSAGES
/testbed/django/contrib/sessions/locale/et
/testbed/django/contrib/sessions/locale/et/LC_MESSAGES
/testbed/django/contrib/sessions/locale/eu
/testbed/django/contrib/sessions/locale/eu/LC_MESSAGES
/testbed/django/contrib/sessions/locale/fa
/testbed/django/contrib/sessions/locale/fa/LC_MESSAGES
/testbed/django/contrib/sessions/locale/fi
/testbed/django/contrib/sessions/locale/fi/LC_MESSAGES
/testbed/django/contrib/sessions/locale/fr
/testbed/django/contrib/sessions/locale/fr/LC_MESSAGES
/testbed/django/contrib/sessions/locale/fy
/testbed/django/contrib/sessions/locale/fy/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ga
/testbed/django/contrib/sessions/locale/ga/LC_MESSAGES
/testbed/django/contrib/sessions/locale/gd
/testbed/django/contrib/sessions/locale/gd/LC_MESSAGES
/testbed/django/contrib/sessions/locale/gl
/testbed/django/contrib/sessions/locale/gl/LC_MESSAGES
/testbed/django/contrib/sessions/locale/he
/testbed/django/contrib/sessions/locale/he/LC_MESSAGES
/testbed/django/contrib/sessions/locale/hi
/testbed/django/contrib/sessions/locale/hi/LC_MESSAGES
/testbed/django/contrib/sessions/locale/hr
/testbed/django/contrib/sessions/locale/hr/LC_MESSAGES
/testbed/django/contrib/sessions/locale/hsb
/testbed/django/contrib/sessions/locale/hsb/LC_MESSAGES
/testbed/django/contrib/sessions/locale/hu
/testbed/django/contrib/sessions/locale/hu/LC_MESSAGES
/testbed/django/contrib/sessions/locale/hy
/testbed/django/contrib/sessions/locale/hy/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ia
/testbed/django/contrib/sessions/locale/ia/LC_MESSAGES
/testbed/django/contrib/sessions/locale/id
/testbed/django/contrib/sessions/locale/id/LC_MESSAGES
/testbed/django/contrib/sessions/locale/io
/testbed/django/contrib/sessions/locale/io/LC_MESSAGES
/testbed/django/contrib/sessions/locale/is
/testbed/django/contrib/sessions/locale/is/LC_MESSAGES
/testbed/django/contrib/sessions/locale/it
/testbed/django/contrib/sessions/locale/it/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ja
/testbed/django/contrib/sessions/locale/ja/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ka
/testbed/django/contrib/sessions/locale/ka/LC_MESSAGES
/testbed/django/contrib/sessions/locale/kab
/testbed/django/contrib/sessions/locale/kab/LC_MESSAGES
/testbed/django/contrib/sessions/locale/kk
/testbed/django/contrib/sessions/locale/kk/LC_MESSAGES
/testbed/django/contrib/sessions/locale/km
/testbed/django/contrib/sessions/locale/km/LC_MESSAGES
/testbed/django/contrib/sessions/locale/kn
/testbed/django/contrib/sessions/locale/kn/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ko
/testbed/django/contrib/sessions/locale/ko/LC_MESSAGES
/testbed/django/contrib/sessions/locale/lb
/testbed/django/contrib/sessions/locale/lb/LC_MESSAGES
/testbed/django/contrib/sessions/locale/lt
/testbed/django/contrib/sessions/locale/lt/LC_MESSAGES
/testbed/django/contrib/sessions/locale/lv
/testbed/django/contrib/sessions/locale/lv/LC_MESSAGES
/testbed/django/contrib/sessions/locale/mk
/testbed/django/contrib/sessions/locale/mk/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ml
/testbed/django/contrib/sessions/locale/ml/LC_MESSAGES
/testbed/django/contrib/sessions/locale/mn
/testbed/django/contrib/sessions/locale/mn/LC_MESSAGES
/testbed/django/contrib/sessions/locale/mr
/testbed/django/contrib/sessions/locale/mr/LC_MESSAGES
/testbed/django/contrib/sessions/locale/my
/testbed/django/contrib/sessions/locale/my/LC_MESSAGES
/testbed/django/contrib/sessions/locale/nb
/testbed/django/contrib/sessions/locale/nb/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ne
/testbed/django/contrib/sessions/locale/ne/LC_MESSAGES
/testbed/django/contrib/sessions/locale/nl
/testbed/django/contrib/sessions/locale/nl/LC_MESSAGES
/testbed/django/contrib/sessions/locale/nn
/testbed/django/contrib/sessions/locale/nn/LC_MESSAGES
/testbed/django/contrib/sessions/locale/os
/testbed/django/contrib/sessions/locale/os/LC_MESSAGES
/testbed/django/contrib/sessions/locale/pa
/testbed/django/contrib/sessions/locale/pa/LC_MESSAGES
/testbed/django/contrib/sessions/locale/pl
/testbed/django/contrib/sessions/locale/pl/LC_MESSAGES
/testbed/django/contrib/sessions/locale/pt
/testbed/django/contrib/sessions/locale/pt/LC_MESSAGES
/testbed/django/contrib/sessions/locale/pt_BR
/testbed/django/contrib/sessions/locale/pt_BR/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ro
/testbed/django/contrib/sessions/locale/ro/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ru
/testbed/django/contrib/sessions/locale/ru/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sk
/testbed/django/contrib/sessions/locale/sk/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sl
/testbed/django/contrib/sessions/locale/sl/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sq
/testbed/django/contrib/sessions/locale/sq/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sr
/testbed/django/contrib/sessions/locale/sr/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sr_Latn
/testbed/django/contrib/sessions/locale/sr_Latn/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sv
/testbed/django/contrib/sessions/locale/sv/LC_MESSAGES
/testbed/django/contrib/sessions/locale/sw
/testbed/django/contrib/sessions/locale/sw/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ta
/testbed/django/contrib/sessions/locale/ta/LC_MESSAGES
/testbed/django/contrib/sessions/locale/te
/testbed/django/contrib/sessions/locale/te/LC_MESSAGES
/testbed/django/contrib/sessions/locale/th
/testbed/django/contrib/sessions/locale/th/LC_MESSAGES
/testbed/django/contrib/sessions/locale/tr
/testbed/django/contrib/sessions/locale/tr/LC_MESSAGES
/testbed/django/contrib/sessions/locale/tt
/testbed/django/contrib/sessions/locale/tt/LC_MESSAGES
/testbed/django/contrib/sessions/locale/udm
/testbed/django/contrib/sessions/locale/udm/LC_MESSAGES
/testbed/django/contrib/sessions/locale/uk
/testbed/django/contrib/sessions/locale/uk/LC_MESSAGES
/testbed/django/contrib/sessions/locale/ur
/testbed/django/contrib/sessions/locale/ur/LC_MESSAGES
/testbed/django/contrib/sessions/locale/uz
/testbed/django/contrib/sessions/locale/uz/LC_MESSAGES
/testbed/django/contrib/sessions/locale/vi
/testbed/django/contrib/sessions/locale/vi/LC_MESSAGES
/testbed/django/contrib/sessions/locale/zh_Hans
/testbed/django/contrib/sessions/locale/zh_Hans/LC_MESSAGES
/testbed/django/contrib/sessions/locale/zh_Hant
/testbed/django/contrib/sessions/locale/zh_Hant/LC_MESSAGES
/testbed/django/contrib/sessions/management
/testbed/django/contrib/sessions/management/commands
/testbed/django/contrib/sessions/migrations
/testbed/django/contrib/sitemaps
/testbed/django/contrib/sitemaps/management
/testbed/django/contrib/sitemaps/management/commands
/testbed/django/contrib/sitemaps/templates
/testbed/django/contrib/sites
/testbed/django/contrib/sites/locale
/testbed/django/contrib/sites/locale/af
/testbed/django/contrib/sites/locale/af/LC_MESSAGES
/testbed/django/contrib/sites/locale/ar
/testbed/django/contrib/sites/locale/ar/LC_MESSAGES
/testbed/django/contrib/sites/locale/ast
/testbed/django/contrib/sites/locale/ast/LC_MESSAGES
/testbed/django/contrib/sites/locale/az
/testbed/django/contrib/sites/locale/az/LC_MESSAGES
/testbed/django/contrib/sites/locale/be
/testbed/django/contrib/sites/locale/be/LC_MESSAGES
/testbed/django/contrib/sites/locale/bg
/testbed/django/contrib/sites/locale/bg/LC_MESSAGES
/testbed/django/contrib/sites/locale/bn
/testbed/django/contrib/sites/locale/bn/LC_MESSAGES
/testbed/django/contrib/sites/locale/br
/testbed/django/contrib/sites/locale/br/LC_MESSAGES
/testbed/django/contrib/sites/locale/bs
/testbed/django/contrib/sites/locale/bs/LC_MESSAGES
/testbed/django/contrib/sites/locale/ca
/testbed/django/contrib/sites/locale/ca/LC_MESSAGES
/testbed/django/contrib/sites/locale/cs
/testbed/django/contrib/sites/locale/cs/LC_MESSAGES
/testbed/django/contrib/sites/locale/cy
/testbed/django/contrib/sites/locale/cy/LC_MESSAGES
/testbed/django/contrib/sites/locale/da
/testbed/django/contrib/sites/locale/da/LC_MESSAGES
/testbed/django/contrib/sites/locale/de
/testbed/django/contrib/sites/locale/de/LC_MESSAGES
/testbed/django/contrib/sites/locale/dsb
/testbed/django/contrib/sites/locale/dsb/LC_MESSAGES
/testbed/django/contrib/sites/locale/el
/testbed/django/contrib/sites/locale/el/LC_MESSAGES
/testbed/django/contrib/sites/locale/en
/testbed/django/contrib/sites/locale/en/LC_MESSAGES
/testbed/django/contrib/sites/locale/en_AU
/testbed/django/contrib/sites/locale/en_AU/LC_MESSAGES
/testbed/django/contrib/sites/l
```

---

## STEP 4

### RESPONSE
```
Let's search for files related to the `__isnull` lookup:
```

### ACTION
```
find /testbed -type f -name "*.py" | xargs grep -l "__isnull" | head -20
```

### OBSERVATION
```
/testbed/tests/db_functions/text/test_left.py
/testbed/tests/db_functions/text/test_substr.py
/testbed/tests/db_functions/text/test_right.py
/testbed/tests/aggregation_regress/tests.py
/testbed/tests/admin_views/models.py
/testbed/tests/admin_views/tests.py
/testbed/tests/generic_relations_regress/tests.py
/testbed/tests/delete_regress/tests.py
/testbed/tests/queries/tests.py
/testbed/tests/queries/test_query.py
/testbed/tests/queries/test_bulk_update.py
/testbed/tests/ordering/tests.py
/testbed/tests/null_queries/tests.py
/testbed/tests/null_fk/tests.py
/testbed/tests/generic_relations/tests.py
/testbed/tests/expressions/tests.py
/testbed/tests/model_inheritance_regress/tests.py
/testbed/tests/postgres_tests/test_array.py
/testbed/tests/postgres_tests/test_ranges.py
/testbed/tests/postgres_tests/test_json.py
```

---

## STEP 5

### RESPONSE
```
Let's look for the implementation of the `__isnull` lookup in the Django codebase:
```

### ACTION
```
find /testbed/django -type f -name "*.py" | xargs grep -l "class IsNull" | head -10
```

### OBSERVATION
```
/testbed/django/db/models/lookups.py
```

---

## STEP 6

### RESPONSE
```
Let's examine the `IsNull` lookup implementation:
```

### ACTION
```
str_replace_editor view /testbed/django/db/models/lookups.py
```

### OBSERVATION
```
<NOTE>This file is too large to display entirely. Showing abbreviated version. Please use `str_replace_editor view` with the `view_range` parameter to show selected lines next.</NOTE>
     1 import itertools
     2 import math
     3 from copy import copy
     4 
     5 from django.core.exceptions import EmptyResultSet
     6 from django.db.models.expressions import Case, Exists, Func, Value, When
     7 from django.db.models.fields import (
     8     BooleanField, CharField, DateTimeField, Field, IntegerField, UUIDField,
     9 )
    10 from django.db.models.query_utils import RegisterLookupMixin
    11 from django.utils.datastructures import OrderedSet
    12 from django.utils.functional import cached_property
    13 
    14 
    15 class Lookup:
    16     lookup_name = None
    17     prepare_rhs = True
    18     can_use_none_as_rhs = False
    19 
    20     def __init__(self, lhs, rhs):
    21 ... eliding lines 21-33 ...
    34 
    35     def apply_bilateral_transforms(self, value):
    36         for transform in self.bilateral_transforms:
    37             value = transform(value)
    38         return value
    39 
    40     def batch_process_rhs(self, compiler, connection, rhs=None):
    41 ... eliding lines 41-55 ...
    56 
    57     def get_source_expressions(self):
    58         if self.rhs_is_direct_value():
    59             return [self.lhs]
    60         return [self.lhs, self.rhs]
    61 
    62     def set_source_expressions(self, new_exprs):
    63         if len(new_exprs) == 1:
    64             self.lhs = new_exprs[0]
    65         else:
    66             self.lhs, self.rhs = new_exprs
    67 
    68     def get_prep_lookup(self):
    69         if hasattr(self.rhs, 'resolve_expression'):
    70             return self.rhs
    71         if self.prepare_rhs and hasattr(self.lhs.output_field, 'get_prep_value'):
    72             return self.lhs.output_field.get_prep_value(self.rhs)
    73         return self.rhs
    74 
    75     def get_db_prep_lookup(self, value, connection):
    76         return ('%s', [value])
    77 
    78     def process_lhs(self, compiler, connection, lhs=None):
    79         lhs = lhs or self.lhs
    80         if hasattr(lhs, 'resolve_expression'):
    81             lhs = lhs.resolve_expression(compiler.query)
    82         return compiler.compile(lhs)
    83 
    84     def process_rhs(self, compiler, connection):
    85 ... eliding lines 85-96 ...
    97 
    98     def rhs_is_direct_value(self):
    99         return not hasattr(self.rhs, 'as_sql')
   100 
   101     def relabeled_clone(self, relabels):
   102         new = copy(self)
   103         new.lhs = new.lhs.relabeled_clone(relabels)
   104         if hasattr(new.rhs, 'relabeled_clone'):
   105             new.rhs = new.rhs.relabeled_clone(relabels)
   106         return new
   107 
   108     def get_group_by_cols(self, alias=None):
   109         cols = self.lhs.get_group_by_cols()
   110         if hasattr(self.rhs, 'get_group_by_cols'):
   111             cols.extend(self.rhs.get_group_by_cols())
   112         return cols
   113 
   114     def as_sql(self, compiler, connection):
   115         raise NotImplementedError
   116 
   117     def as_oracle(self, compiler, connection):
   118         # Oracle doesn't allow EXISTS() to be compared to another expression
   119         # unless it's wrapped in a CASE WHEN.
   120 ... eliding lines 120-128 ...
   129 
   130     @cached_property
   131     def contains_aggregate(self):
   132         return self.lhs.contains_aggregate or getattr(self.rhs, 'contains_aggregate', False)
   133 
   134     @cached_property
   135     def contains_over_clause(self):
   136         return self.lhs.contains_over_clause or getattr(self.rhs, 'contains_over_clause', False)
   137 
   138     @property
   139     def is_summary(self):
   140         return self.lhs.is_summary or getattr(self.rhs, 'is_summary', False)
   141 
   142 
   143 class Transform(RegisterLookupMixin, Func):
   144     """
   145     RegisterLookupMixin() is first so that get_lookup() and get_transform()
   146     first examine self and then check output_field.
   147     """
   148     bilateral = False
   149     arity = 1
   150 
   151     @property
   152     def lhs(self):
   153         return self.get_source_expressions()[0]
   154 
   155     def get_bilateral_transforms(self):
   156 ... eliding lines 156-162 ...
   163 
   164 
   165 class BuiltinLookup(Lookup):
   166     def process_lhs(self, compiler, connection, lhs=None):
   167 ... eliding lines 167-173 ...
   174 
   175     def as_sql(self, compiler, connection):
   176         lhs_sql, params = self.process_lhs(compiler, connection)
   177         rhs_sql, rhs_params = self.process_rhs(compiler, connection)
   178         params.extend(rhs_params)
   179         rhs_sql = self.get_rhs_op(connection, rhs_sql)
   180         return '%s %s' % (lhs_sql, rhs_sql), params
   181 
   182     def get_rhs_op(self, connection, rhs):
   183         return connection.operators[self.lookup_name] % rhs
   184 
   185 
   186 class FieldGetDbPrepValueMixin:
   187     """
   188     Some lookups require Field.get_db_prep_value() to be called on their
   189     inputs.
   190     """
   191     get_db_prep_lookup_value_is_iterable = False
   192 
   193     def get_db_prep_lookup(self, value, connection):
   194         # For relational fields, use the 'target_field' attribute of the
   195         # output_field.
   196 ... eliding lines 196-203 ...
   204 
   205 
   206 class FieldGetDbPrepValueIterableMixin(FieldGetDbPrepValueMixin):
   207     """
   208     Some lookups require Field.get_db_prep_value() to be called on each value
   209     in an iterable.
   210     """
   211     get_db_prep_lookup_value_is_iterable = True
   212 
   213     def get_prep_lookup(self):
   214 ... eliding lines 214-225 ...
   226 
   227     def process_rhs(self, compiler, connection):
   228 ... eliding lines 228-233 ...
   234 
   235     def resolve_expression_parameter(self, compiler, connection, sql, param):
   236 ... eliding lines 236-241 ...
   242 
   243     def batch_process_rhs(self, compiler, connection, rhs=None):
   244 ... eliding lines 244-254 ...
   255 
   256 
   257 @Field.register_lookup
   258 class Exact(FieldGetDbPrepValueMixin, BuiltinLookup):
   259     lookup_name = 'exact'
   260 
   261     def process_rhs(self, compiler, connection):
   262 ... eliding lines 262-273 ...
   274 
   275 
   276 @Field.register_lookup
   277 class IExact(BuiltinLookup):
   278     lookup_name = 'iexact'
   279     prepare_rhs = False
   280 
   281     def process_rhs(self, qn, connection):
   282         rhs, params = super().process_rhs(qn, connection)
   283         if params:
   284             params[0] = connection.ops.prep_for_iexact_query(params[0])
   285         return rhs, params
   286 
   287 
   288 @Field.register_lookup
   289 class GreaterThan(FieldGetDbPrepValueMixin, BuiltinLookup):
   290     lookup_name = 'gt'
   291 
   292 
   293 @Field.register_lookup
   294 class GreaterThanOrEqual(FieldGetDbPrepValueMixin, BuiltinLookup):
   295     lookup_name = 'gte'
   296 
   297 
   298 @Field.register_lookup
   299 class LessThan(FieldGetDbPrepValueMixin, BuiltinLookup):
   300     lookup_name = 'lt'
   301 
   302 
   303 @Field.register_lookup
   304 class LessThanOrEqual(FieldGetDbPrepValueMixin, BuiltinLookup):
   305     lookup_name = 'lte'
   306 
   307 
   308 class IntegerFieldFloatRounding:
   309     """
   310     Allow floats to work as query values for IntegerField. Without this, the
   311     decimal portion of the float would always be discarded.
   312     """
   313     def get_prep_lookup(self):
   314         if isinstance(self.rhs, float):
   315             self.rhs = math.ceil(self.rhs)
   316         return super().get_prep_lookup()
   317 
   318 
   319 @IntegerField.register_lookup
   320 class IntegerGreaterThanOrEqual(IntegerFieldFloatRounding, GreaterThanOrEqual):
   321     pass
   322 
   323 
   324 @IntegerField.register_lookup
   325 class IntegerLessThan(IntegerFieldFloatRounding, LessThan):
   326     pass
   327 
   328 
   329 @Field.register_lookup
   330 class In(FieldGetDbPrepValueIterableMixin, BuiltinLookup):
   331     lookup_name = 'in'
   332 
   333     def process_rhs(self, compiler, connection):
   334 ... eliding lines 334-359 ...
   360 
   361     def get_rhs_op(self, connection, rhs):
   362         return 'IN %s' % rhs
   363 
   364     def as_sql(self, compiler, connection):
   365         max_in_list_size = connection.ops.max_in_list_size()
   366         if self.rhs_is_direct_value() and max_in_list_size and len(self.rhs) > max_in_list_size:
   367             return self.split_parameter_list_as_sql(compiler, connection)
   368         return super().as_sql(compiler, connection)
   369 
   370     def split_parameter_list_as_sql(self, compiler, connection):
   371         # This is a special case for databases which limit the number of
   372         # elements which can appear in an 'IN' clause.
   373 ... eliding lines 373-390 ...
   391 
   392 
   393 class PatternLookup(BuiltinLookup):
   394     param_pattern = '%%%s%%'
   395     prepare_rhs = False
   396 
   397     def get_rhs_op(self, connection, rhs):
   398         # Assume we are in startswith. We need to produce SQL like:
   399         #     col LIKE %s, ['thevalue%']
   400         # For python values we can (and should) do that directly in Python,
   401         # but if the value is for example reference to other column, then
   402         # we need to add the % pattern match to the lookup by something like
   403         #     col LIKE othercol || '%%'
   404         # So, for Python values we don't need any special pattern, but for
   405         # SQL reference values or SQL transformations we need the correct
   406         # pattern added.
   407         if hasattr(self.rhs, 'as_sql') or self.bilateral_transforms:
   408             pattern = connection.pattern_ops[self.lookup_name].format(connection.pattern_esc)
   409             return pattern.format(rhs)
   410         else:
   411             return super().get_rhs_op(connection, rhs)
   412 
   413     def process_rhs(self, qn, connection):
   414         rhs, params = super().process_rhs(qn, connection)
   415         if self.rhs_is_direct_value() and params and not self.bilateral_transforms:
   416             params[0] = self.param_pattern % connection.ops.prep_for_like_query(params[0])
   417         return rhs, params
   418 
   419 
   420 @Field.register_lookup
   421 class Contains(PatternLookup):
   422     lookup_name = 'contains'
   423 
   424 
   425 @Field.register_lookup
   426 class IContains(Contains):
   427     lookup_name = 'icontains'
   428 
   429 
   430 @Field.register_lookup
   431 class StartsWith(PatternLookup):
   432     lookup_name = 'startswith'
   433     param_pattern = '%s%%'
   434 
   435 
   436 @Field.register_lookup
   437 class IStartsWith(StartsWith):
   438     lookup_name = 'istartswith'
   439 
   440 
   441 @Field.register_lookup
   442 class EndsWith(PatternLookup):
   443     lookup_name = 'endswith'
   444     param_pattern = '%%%s'
   445 
   446 
   447 @Field.register_lookup
   448 class IEndsWith(EndsWith):
   449     lookup_name = 'iendswith'
   450 
   451 
   452 @Field.register_lookup
   453 class Range(FieldGetDbPrepValueIterableMixin, BuiltinLookup):
   454     lookup_name = 'range'
   455 
   456     def get_rhs_op(self, connection, rhs):
   457         return "BETWEEN %s AND %s" % (rhs[0], rhs[1])
   458 
   459 
   460 @Field.register_lookup
   461 class IsNull(BuiltinLookup):
   462     lookup_name = 'isnull'
   463     prepare_rhs = False
   464 
   465     def as_sql(self, compiler, connection):
   466         sql, params = compiler.compile(self.lhs)
   467         if self.rhs:
   468             return "%s IS NULL" % sql, params
   469         else:
   470             return "%s IS NOT NULL" % sql, params
   471 
   472 
   473 @Field.register_lookup
   474 class Regex(BuiltinLookup):
   475     lookup_name = 'regex'
   476     prepare_rhs = False
   477 
   478     def as_sql(self, compiler, connection):
   479 ... eliding lines 479-485 ...
   486 
   487 
   488 @Field.register_lookup
   489 class IRegex(Regex):
   490     lookup_name = 'iregex'
   491 
   492 
   493 class YearLookup(Lookup):
   494     def year_lookup_bounds(self, connection, year):
   495 ... eliding lines 495-500 ...
   501 
   502     def as_sql(self, compiler, connection):
   503         # Avoid the extract operation if the rhs is a direct value to allow
   504         # indexes to be used.
   505 ... eliding lines 505-514 ...
   515 
   516     def get_direct_rhs_sql(self, connection, rhs):
   517         return connection.operators[self.lookup_name] % rhs
   518 
   519     def get_bound_params(self, start, finish):
   520         raise NotImplementedError(
   521             'subclasses of YearLookup must provide a get_bound_params() method'
   522         )
   523 
   524 
   525 class YearExact(YearLookup, Exact):
   526     def get_direct_rhs_sql(self, connection, rhs):
   527         return 'BETWEEN %s AND %s'
   528 
   529     def get_bound_params(self, start, finish):
   530         return (start, finish)
   531 
   532 
   533 class YearGt(YearLookup, GreaterThan):
   534     def get_bound_params(self, start, finish):
   535         return (finish,)
   536 
   537 
   538 class YearGte(YearLookup, GreaterThanOrEqual):
   539     def get_bound_params(self, start, finish):
   540         return (start,)
   541 
   542 
   543 class YearLt(YearLookup, LessThan):
   544     def get_bound_params(self, start, finish):
   545         return (start,)
   546 
   547 
   548 class YearLte(YearLookup, LessThanOrEqual):
   549     def get_bound_params(self, start, finish):
   550         return (finish,)
   551 
   552 
   553 class UUIDTextMixin:
   554     """
   555     Strip hyphens from a value when filtering a UUIDField on backends without
   556     a native datatype for UUID.
   557     """
   558     def process_rhs(self, qn, connection):
   559 ... eliding lines 559-565 ...
   566 
   567 
   568 @UUIDField.register_lookup
   569 class UUIDIExact(UUIDTextMixin, IExact):
   570     pass
   571 
   572 
   573 @UUIDField.register_lookup
   574 class UUIDContains(UUIDTextMixin, Contains):
   575     pass
   576 
   577 
   578 @UUIDField.register_lookup
   579 class UUIDIContains(UUIDTextMixin, IContains):
   580     pass
   581 
   582 
   583 @UUIDField.register_lookup
   584 class UUIDStartsWith(UUIDTextMixin, StartsWith):
   585     pass
   586 
   587 
   588 @UUIDField.register_lookup
   589 class UUIDIStartsWith(UUIDTextMixin, IStartsWith):
   590     pass
   591 
   592 
   593 @UUIDField.register_lookup
   594 class UUIDEndsWith(UUIDTextMixin, EndsWith):
   595     pass
   596 
   597 
   598 @UUIDField.register_lookup
   599 class UUIDIEndsWith(UUIDTextMixin, IEndsWith):
   600     pass
<IMPORTANT><NOTE>The above file has been abbreviated. Please use `str_replace editor view` with `view_range` to look at relevant files in detail.</NOTE></IMPORTANT>
```

---

## STEP 7

### RESPONSE
```
Let's look at the `IsNull` lookup implementation in more detail:
```

### ACTION
```
str_replace_editor view /testbed/django/db/models/lookups.py  --view_range 460 471
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/db/models/lookups.py:
   460	@Field.register_lookup
   461	class IsNull(BuiltinLookup):
   462	    lookup_name = 'isnull'
   463	    prepare_rhs = False
   464	
   465	    def as_sql(self, compiler, connection):
   466	        sql, params = compiler.compile(self.lhs)
   467	        if self.rhs:
   468	            return "%s IS NULL" % sql, params
   469	        else:
   470	            return "%s IS NOT NULL" % sql, params
   471
```

---

## STEP 8

### RESPONSE
```
Now I understand the issue. The `IsNull` lookup is checking if `self.rhs` is truthy or falsey, but it's not explicitly checking if it's a boolean value. According to the PR description, we should modify this to raise an error if a non-boolean value is provided.

Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_isnull_issue.py --file_text 'import os
import sys
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DATABASES={
        '"'"'default'"'"': {
            '"'"'ENGINE'"'"': '"'"'django.db.backends.sqlite3'"'"',
            '"'"'NAME'"'"': '"'"':memory:'"'"',
        }
    },
    INSTALLED_APPS=[
        '"'"'django.contrib.contenttypes'"'"',
        '"'"'django.contrib.auth'"'"',
    ],
)

django.setup()

from django.db import models
from django.db.models import Q

# Create a simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        app_label = '"'"'test_app'"'"'

# Create the tables in the in-memory database
from django.db import connection
connection.create_schema()

# Insert some test data
TestModel.objects.create(name="Test1")
TestModel.objects.create(name=None)

print("Current behavior:")
print("Using boolean True:")
print(list(TestModel.objects.filter(name__isnull=True)))

print("\nUsing boolean False:")
print(list(TestModel.objects.filter(name__isnull=False)))

print("\nUsing non-boolean value (integer 1):")
print(list(TestModel.objects.filter(name__isnull=1)))

print("\nUsing non-boolean value (integer 0):")
print(list(TestModel.objects.filter(name__isnull=0)))

print("\nUsing non-boolean value (string '"'"'yes'"'"'):")
print(list(TestModel.objects.filter(name__isnull='"'"'yes'"'"')))

print("\nUsing non-boolean value (empty string):")
print(list(TestModel.objects.filter(name__isnull='"'"''"'"')))'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_isnull_issue.py
```

---

## STEP 9

### RESPONSE
```
Let's run the script to see the current behavior:
```

### ACTION
```
cd /testbed && python reproduce_isnull_issue.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "reproduce_isnull_issue.py", line 34, in <module>
      connection.create_schema()
    File "/testbed/django/db/__init__.py", line 28, in __getattr__
      return getattr(connections[DEFAULT_DB_ALIAS], item)
  AttributeError: 'DatabaseWrapper' object has no attribute 'create_schema'
```

---

## STEP 10

### RESPONSE
```
Let's fix the script:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_isnull_issue.py   --old_str 'import os
import sys
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DATABASES={
        '"'"'default'"'"': {
            '"'"'ENGINE'"'"': '"'"'django.db.backends.sqlite3'"'"',
            '"'"'NAME'"'"': '"'"':memory:'"'"',
        }
    },
    INSTALLED_APPS=[
        '"'"'django.contrib.contenttypes'"'"',
        '"'"'django.contrib.auth'"'"',
    ],
)

django.setup()

from django.db import models
from django.db.models import Q

# Create a simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        app_label = '"'"'test_app'"'"'

# Create the tables in the in-memory database
from django.db import connection
connection.create_schema()' --new_str 'import os
import sys
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DATABASES={
        '"'"'default'"'"': {
            '"'"'ENGINE'"'"': '"'"'django.db.backends.sqlite3'"'"',
            '"'"'NAME'"'"': '"'"':memory:'"'"',
        }
    },
    INSTALLED_APPS=[
        '"'"'django.contrib.contenttypes'"'"',
        '"'"'django.contrib.auth'"'"',
    ],
)

django.setup()

from django.db import models
from django.db.models import Q

# Create a simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        app_label = '"'"'test_app'"'"'

# Create the tables in the in-memory database
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(TestModel)'
```

### OBSERVATION
```
The file /testbed/reproduce_isnull_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_isnull_issue.py:
     1	import os
     2	import sys
     3	import django
     4	from django.conf import settings
     5	
     6	# Configure Django settings
     7	settings.configure(
     8	    DATABASES={
     9	        'default': {
    10	            'ENGINE': 'django.db.backends.sqlite3',
    11	            'NAME': ':memory:',
    12	        }
    13	    },
    14	    INSTALLED_APPS=[
    15	        'django.contrib.contenttypes',
    16	        'django.contrib.auth',
    17	    ],
    18	)
    19	
    20	django.setup()
    21	
    22	from django.db import models
    23	from django.db.models import Q
    24	
    25	# Create a simple model for testing
    26	class TestModel(models.Model):
    27	    name = models.CharField(max_length=100, null=True)
    28	
    29	    class Meta:
    30	        app_label = 'test_app'
    31	
    32	# Create the tables in the in-memory database
    33	from django.db import connection
    34	with connection.schema_editor() as schema_editor:
    35	    schema_editor.create_model(TestModel)
    36	
    37	# Insert some test data
    38	TestModel.objects.create(name="Test1")
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 11

### RESPONSE
```
Let's run the script again:
```

### ACTION
```
cd /testbed && python reproduce_isnull_issue.py
```

### OBSERVATION
```
Current behavior:
Using boolean True:
[<TestModel: TestModel object (2)>]

Using boolean False:
[<TestModel: TestModel object (1)>]

Using non-boolean value (integer 1):
[<TestModel: TestModel object (2)>]

Using non-boolean value (integer 0):
[<TestModel: TestModel object (1)>]

Using non-boolean value (string 'yes'):
[<TestModel: TestModel object (2)>]

Using non-boolean value (empty string):
[<TestModel: TestModel object (1)>]
```

---

## STEP 12

### RESPONSE
```
Now we can see the issue. The `__isnull` lookup is accepting non-boolean values and treating them as truthy or falsey. According to the PR description, we should modify the `IsNull` lookup to raise an error if a non-boolean value is provided.

Let's modify the `IsNull` lookup implementation:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/db/models/lookups.py   --old_str '@Field.register_lookup
class IsNull(BuiltinLookup):
    lookup_name = '"'"'isnull'"'"'
    prepare_rhs = False

    def as_sql(self, compiler, connection):
        sql, params = compiler.compile(self.lhs)
        if self.rhs:
            return "%s IS NULL" % sql, params
        else:
            return "%s IS NOT NULL" % sql, params' --new_str '@Field.register_lookup
class IsNull(BuiltinLookup):
    lookup_name = '"'"'isnull'"'"'
    prepare_rhs = False

    def get_prep_lookup(self):
        if not isinstance(self.rhs, bool):
            raise ValueError(
                '"'"'The __isnull lookup is meant to be used with a boolean value. '"'"'
                '"'"'Got %r instead.'"'"' % self.rhs
            )
        return self.rhs

    def as_sql(self, compiler, connection):
        sql, params = compiler.compile(self.lhs)
        if self.rhs:
            return "%s IS NULL" % sql, params
        else:
            return "%s IS NOT NULL" % sql, params'
```

### OBSERVATION
```
The file /testbed/django/db/models/lookups.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/db/models/lookups.py:
   455	
   456	    def get_rhs_op(self, connection, rhs):
   457	        return "BETWEEN %s AND %s" % (rhs[0], rhs[1])
   458	
   459	
   460	@Field.register_lookup
   461	class IsNull(BuiltinLookup):
   462	    lookup_name = 'isnull'
   463	    prepare_rhs = False
   464	
   465	    def get_prep_lookup(self):
   466	        if not isinstance(self.rhs, bool):
   467	            raise ValueError(
   468	                'The __isnull lookup is meant to be used with a boolean value. '
   469	                'Got %r instead.' % self.rhs
   470	            )
   471	        return self.rhs
   472	
   473	    def as_sql(self, compiler, connection):
   474	        sql, params = compiler.compile(self.lhs)
   475	        if self.rhs:
   476	            return "%s IS NULL" % sql, params
   477	        else:
   478	            return "%s IS NOT NULL" % sql, params
   479	
   480	
   481	@Field.register_lookup
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 13

### RESPONSE
```
Now let's run our script again to see if the changes work as expected:
```

### ACTION
```
cd /testbed && python reproduce_isnull_issue.py
```

### OBSERVATION
```
ERROR:
  Current behavior:
  Using boolean True:
  [<TestModel: TestModel object (2)>]
  
  Using boolean False:
  [<TestModel: TestModel object (1)>]
  
  Using non-boolean value (integer 1):
  Traceback (most recent call last):
    File "reproduce_isnull_issue.py", line 49, in <module>
      print(list(TestModel.objects.filter(name__isnull=1)))
    File "/testbed/django/db/models/manager.py", line 82, in manager_method
      return getattr(self.get_queryset(), name)(*args, **kwargs)
    File "/testbed/django/db/models/query.py", line 901, in filter
      return self._filter_or_exclude(False, *args, **kwargs)
    File "/testbed/django/db/models/query.py", line 920, in _filter_or_exclude
      clone.query.add_q(Q(*args, **kwargs))
    File "/testbed/django/db/models/sql/query.py", line 1348, in add_q
      clause, _ = self._add_q(q_object, self.used_aliases)
    File "/testbed/django/db/models/sql/query.py", line 1376, in _add_q
      split_subq=split_subq, simple_col=simple_col,
    File "/testbed/django/db/models/sql/query.py", line 1309, in build_filter
      condition = self.build_lookup(lookups, col, value)
    File "/testbed/django/db/models/sql/query.py", line 1166, in build_lookup
      lookup = lookup_class(lhs, rhs)
    File "/testbed/django/db/models/lookups.py", line 22, in __init__
      self.rhs = self.get_prep_lookup()
    File "/testbed/django/db/models/lookups.py", line 469, in get_prep_lookup
      'Got %r instead.' % self.rhs
  ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1 instead.
```

---

## STEP 14

### RESPONSE
```
Great! Our changes are working as expected. The `__isnull` lookup now raises a `ValueError` when a non-boolean value is provided.

Let's create a more comprehensive test script to ensure our fix handles all edge cases:
```

### ACTION
```
str_replace_editor create /testbed/test_isnull_fix.py --file_text 'import os
import sys
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DATABASES={
        '"'"'default'"'"': {
            '"'"'ENGINE'"'"': '"'"'django.db.backends.sqlite3'"'"',
            '"'"'NAME'"'"': '"'"':memory:'"'"',
        }
    },
    INSTALLED_APPS=[
        '"'"'django.contrib.contenttypes'"'"',
        '"'"'django.contrib.auth'"'"',
    ],
)

django.setup()

from django.db import models
from django.db.models import Q

# Create a simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100, null=True)

    class Meta:
        app_label = '"'"'test_app'"'"'

# Create the tables in the in-memory database
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(TestModel)

# Insert some test data
TestModel.objects.create(name="Test1")
TestModel.objects.create(name=None)

print("Testing __isnull lookup with various values:")

# Test with boolean values (should work)
try:
    print("\nUsing boolean True:")
    result = list(TestModel.objects.filter(name__isnull=True))
    print(f"Success! Found {len(result)} records")
except Exception as e:
    print(f"Error: {e}")

try:
    print("\nUsing boolean False:")
    result = list(TestModel.objects.filter(name__isnull=False))
    print(f"Success! Found {len(result)} records")
except Exception as e:
    print(f"Error: {e}")

# Test with non-boolean values (should raise ValueError)
test_values = [
    1, 0, "yes", "", [], {}, None, 1.0, 0.0
]

for value in test_values:
    try:
        print(f"\nUsing non-boolean value ({type(value).__name__}): {value}")
        result = list(TestModel.objects.filter(name__isnull=value))
        print(f"Success! Found {len(result)} records")
    except ValueError as e:
        print(f"Correctly raised ValueError: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Test with Q objects
try:
    print("\nUsing Q object with boolean True:")
    result = list(TestModel.objects.filter(Q(name__isnull=True)))
    print(f"Success! Found {len(result)} records")
except Exception as e:
    print(f"Error: {e}")

try:
    print("\nUsing Q object with non-boolean value:")
    result = list(TestModel.objects.filter(Q(name__isnull=1)))
    print(f"Success! Found {len(result)} records")
except ValueError as e:
    print(f"Correctly raised ValueError: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_isnull_fix.py
```

---

## STEP 15

### RESPONSE
```
Let's run the comprehensive test:
```

### ACTION
```
cd /testbed && python test_isnull_fix.py
```

### OBSERVATION
```
Testing __isnull lookup with various values:

Using boolean True:
Success! Found 1 records

Using boolean False:
Success! Found 1 records

Using non-boolean value (int): 1
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1 instead.

Using non-boolean value (int): 0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 0 instead.

Using non-boolean value (str): yes
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 'yes' instead.

Using non-boolean value (str): 
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got '' instead.

Using non-boolean value (list): []
Unexpected error: not enough arguments for format string

Using non-boolean value (dict): {}
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got {} instead.

Using non-boolean value (NoneType): None
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got None instead.

Using non-boolean value (float): 1.0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1.0 instead.

Using non-boolean value (float): 0.0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 0.0 instead.

Using Q object with boolean True:
Success! Found 1 records

Using Q object with non-boolean value:
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1 instead.
```

---

## STEP 16

### RESPONSE
```
We have an issue with the empty list case. Let's fix our error message to handle this case:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/db/models/lookups.py   --old_str '    def get_prep_lookup(self):
        if not isinstance(self.rhs, bool):
            raise ValueError(
                '"'"'The __isnull lookup is meant to be used with a boolean value. '"'"'
                '"'"'Got %r instead.'"'"' % self.rhs
            )
        return self.rhs' --new_str '    def get_prep_lookup(self):
        if not isinstance(self.rhs, bool):
            raise ValueError(
                '"'"'The __isnull lookup is meant to be used with a boolean value. '"'"'
                '"'"'Got {!r} instead.'"'"'.format(self.rhs)
            )
        return self.rhs'
```

### OBSERVATION
```
The file /testbed/django/db/models/lookups.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/db/models/lookups.py:
   460	@Field.register_lookup
   461	class IsNull(BuiltinLookup):
   462	    lookup_name = 'isnull'
   463	    prepare_rhs = False
   464	
   465	    def get_prep_lookup(self):
   466	        if not isinstance(self.rhs, bool):
   467	            raise ValueError(
   468	                'The __isnull lookup is meant to be used with a boolean value. '
   469	                'Got {!r} instead.'.format(self.rhs)
   470	            )
   471	        return self.rhs
   472	
   473	    def as_sql(self, compiler, connection):
   474	        sql, params = compiler.compile(self.lhs)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 17

### RESPONSE
```
Let's run the test again:
```

### ACTION
```
cd /testbed && python test_isnull_fix.py
```

### OBSERVATION
```
Testing __isnull lookup with various values:

Using boolean True:
Success! Found 1 records

Using boolean False:
Success! Found 1 records

Using non-boolean value (int): 1
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1 instead.

Using non-boolean value (int): 0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 0 instead.

Using non-boolean value (str): yes
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 'yes' instead.

Using non-boolean value (str): 
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got '' instead.

Using non-boolean value (list): []
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got () instead.

Using non-boolean value (dict): {}
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got {} instead.

Using non-boolean value (NoneType): None
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got None instead.

Using non-boolean value (float): 1.0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1.0 instead.

Using non-boolean value (float): 0.0
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 0.0 instead.

Using Q object with boolean True:
Success! Found 1 records

Using Q object with non-boolean value:
Correctly raised ValueError: The __isnull lookup is meant to be used with a boolean value. Got 1 instead.
```

---

## STEP 18

### RESPONSE
```
Great! Our fix is now working correctly for all test cases. Let's summarize what we've done:

1. We identified the issue: The `__isnull` lookup was accepting non-boolean values and treating them as truthy or falsey.
2. We modified the `IsNull` lookup class to check if the right-hand side value is a boolean and raise a `ValueError` if it's not.
3. We tested our fix with various types of values to ensure it works correctly.

The fix is minimal and focused on the specific issue mentioned in the PR description. It ensures that the `__isnull` lookup only accepts boolean values, which is more consistent and less confusing for users.

Let's submit our changes:
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.

1. If you made any changes to your code after running the reproduction script, please run the reproduction script again.
  If the reproduction script is failing, please revisit your changes and make sure they are correct.
  If you have already removed your reproduction script, please ignore this step.
2. Remove your reproduction script (if you haven't done so already).
3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
  You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
4. Run the submit command again to confirm.

Here is a list of all of your changes:

<diff>
diff --git a/django/db/models/lookups.py b/django/db/models/lookups.py
index 9344979c56..4411ba67be 100644
--- a/django/db/models/lookups.py
+++ b/django/db/models/lookups.py
@@ -462,6 +462,14 @@ class IsNull(BuiltinLookup):
     lookup_name = 'isnull'
     prepare_rhs = False
 
+    def get_prep_lookup(self):
+        if not isinstance(self.rhs, bool):
+            raise ValueError(
+                'The __isnull lookup is meant to be used with a boolean value. '
+                'Got {!r} instead.'.format(self.rhs)
+            )
+        return self.rhs
+
     def as_sql(self, compiler, connection):
         sql, params = compiler.compile(self.lhs)
         if self.rhs:
diff --git a/reproduce_isnull_issue.py b/reproduce_isnull_issue.py
new file mode 100644
index 0000000000..161c636836
--- /dev/null
+++ b/reproduce_isnull_issue.py
@@ -0,0 +1,58 @@
+import os
+import sys
+import django
+from django.conf import settings
+
+# Configure Django settings
+settings.configure(
+    DATABASES={
+        'default': {
+            'ENGINE': 'django.db.backends.sqlite3',
+            'NAME': ':memory:',
+        }
+    },
+    INSTALLED_APPS=[
+        'django.contrib.contenttypes',
+        'django.contrib.auth',
+    ],
+)
+
+django.setup()
+
+from django.db import models
+from django.db.models import Q
+
+# Create a simple model for testing
+class TestModel(models.Model):
+    name = models.CharField(max_length=100, null=True)
+
+    class Meta:
+        app_label = 'test_app'
+
+# Create the tables in the in-memory database
+from django.db import connection
+with connection.schema_editor() as schema_editor:
+    schema_editor.create_model(TestModel)
+
+# Insert some test data
+TestModel.objects.create(name="Test1")
+TestModel.objects.create(name=None)
+
+print("Current behavior:")
+print("Using boolean True:")
+print(list(TestModel.objects.filter(name__isnull=True)))
+
+print("\nUsing boolean False:")
+print(list(TestModel.objects.filter(name__isnull=False)))
+
+print("\nUsing non-boolean value (integer 1):")
+print(list(TestModel.objects.filter(name__isnull=1)))
+
+print("\nUsing non-boolean value (integer 0):")
+print(list(TestModel.objects.filter(name__isnull=0)))
+
+print("\nUsing non-boolean value (string 'yes'):")
+print(list(TestModel.objects.filter(name__isnull='yes')))
+
+print("\nUsing non-boolean value (empty string):")
+print(list(TestModel.objects.filter(name__isnull='')))
\ No newline at end of file
diff --git a/test_isnull_fix.py b/test_isnull_fix.py
new file mode 100644
index 0000000000..b8c426c1d5
--- /dev/null
+++ b/test_isnull_fix.py
@@ -0,0 +1,88 @@
+import os
+import sys
+import django
+from django.conf import settings
+
+# Configure Django settings
+settings.configure(
+    DATABASES={
+        'default': {
+            'ENGINE': 'django.db.backends.sqlite3',
+            'NAME': ':memory:',
+        }
+    },
+    INSTALLED_APPS=[
+        'django.contrib.contenttypes',
+        'django.contrib.auth',
+    ],
+)
+
+django.setup()
+
+from django.db import models
+from django.db.models import Q
+
+# Create a simple model for testing
+class TestModel(models.Model):
+    name = models.CharField(max_length=100, null=True)
+
+    class Meta:
+        app_label = 'test_app'
+
+# Create the tables in the in-memory database
+from django.db import connection
+with connection.schema_editor() as schema_editor:
+    schema_editor.create_model(TestModel)
+
+# Insert some test data
+TestModel.objects.create(name="Test1")
+TestModel.objects.create(name=None)
+
+print("Testing __isnull lookup with various values:")
+
+# Test with boolean values (should work)
+try:
+    print("\nUsing boolean True:")
+    result = list(TestModel.objects.filter(name__isnull=True))
+    print(f"Success! Found {len(result)} records")
+except Exception as e:
+    print(f"Error: {e}")
+
+try:
+    print("\nUsing boolean False:")
+    result = list(TestModel.objects.filter(name__isnull=False))
+    print(f"Success! Found {len(result)} records")
+except Exception as e:
+    print(f"Error: {e}")
+
+# Test with non-boolean values (should raise ValueError)
+test_values = [
+    1, 0, "yes", "", [], {}, None, 1.0, 0.0
+]
+
+for value in test_values:
+    try:
+        print(f"\nUsing non-boolean value ({type(value).__name__}): {value}")
+        result = list(TestModel.objects.filter(name__isnull=value))
+        print(f"Success! Found {len(result)} records")
+    except ValueError as e:
+        print(f"Correctly raised ValueError: {e}")
+    except Exception as e:
+        print(f"Unexpected error: {e}")
+
+# Test with Q objects
+try:
+    print("\nUsing Q object with boolean True:")
+    result = list(TestModel.objects.filter(Q(name__isnull=True)))
+    print(f"Success! Found {len(result)} records")
+except Exception as e:
+    print(f"Error: {e}")
+
+try:
+    print("\nUsing Q object with non-boolean value:")
+    result = list(TestModel.objects.filter(Q(name__isnull=1)))
+    print(f"Success! Found {len(result)} records")
+except ValueError as e:
+    print(f"Correctly raised ValueError: {e}")
+except Exception as e:
+    print(f"Unexpected error: {e}")
\ No newline at end of file

</diff>
```

---

## STEP 19

### RESPONSE
```
Let's remove our test scripts and submit again:
```

### ACTION
```
rm /testbed/reproduce_isnull_issue.py /testbed/test_isnull_fix.py
```

---

## STEP 20

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/django/db/models/lookups.py b/django/db/models/lookups.py
index 9344979c56..4411ba67be 100644
--- a/django/db/models/lookups.py
+++ b/django/db/models/lookups.py
@@ -462,6 +462,14 @@ class IsNull(BuiltinLookup):
     lookup_name = 'isnull'
     prepare_rhs = False
 
+    def get_prep_lookup(self):
+        if not isinstance(self.rhs, bool):
+            raise ValueError(
+                'The __isnull lookup is meant to be used with a boolean value. '
+                'Got {!r} instead.'.format(self.rhs)
+            )
+        return self.rhs
+
     def as_sql(self, compiler, connection):
         sql, params = compiler.compile(self.lhs)
         if self.rhs:

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/db/models/lookups.py b/django/db/models/lookups.py
--- a/django/db/models/lookups.py
+++ b/django/db/models/lookups.py
@@ -1,5 +1,6 @@
 import itertools
 import math
+import warnings
 from copy import copy
 
 from django.core.exceptions import EmptyResultSet
@@ -9,6 +10,7 @@
 )
 from django.db.models.query_utils import RegisterLookupMixin
 from django.utils.datastructures import OrderedSet
+from django.utils.deprecation import RemovedInDjango40Warning
 from django.utils.functional import cached_property
 
 
@@ -463,6 +465,17 @@ class IsNull(BuiltinLookup):
     prepare_rhs = False
 
     def as_sql(self, compiler, connection):
+        if not isinstance(self.rhs, bool):
+            # When the deprecation ends, replace with:
+            # raise ValueError(
+            #     'The QuerySet value for an isnull lookup must be True or '
+            #     'False.'
+            # )
+            warnings.warn(
+                'Using a non-boolean value for an isnull lookup is '
+                'deprecated, use True or False instead.',
+                RemovedInDjango40Warning,
+            )
         sql, params = compiler.compile(self.lhs)
         if self.rhs:
             return "%s IS NULL" % sql, params

```


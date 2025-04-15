# TRAJECTORY ANALYSIS

## Instance ID: django__django-14411

## Problem Statement
```
Label for ReadOnlyPasswordHashWidget points to non-labelable element.
Description
	 
		(last modified by David Sanders)
	 
In the admin, the label element for the ReadOnlyPasswordHashWidget widget has a 'for' attribute which points to a non-labelable element, since the widget just renders text, not an input. There's no labelable element for the widget, so the label shouldn't have a 'for' attribute.

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with the ReadOnlyPasswordHashWidget label. Let's follow the steps you outlined.

## Step 1: Find and read code relevant to the PR description

First, let's explore the repository structure to locate the relevant files:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | grep -v "test" | sort
```

---

## STEP 2

### RESPONSE
```
Let's try a more general search:
```

### ACTION
```
find /testbed -type f -name "*.py" | sort
```

### OBSERVATION
```
/testbed/django/__init__.py
/testbed/django/__main__.py
/testbed/django/apps/__init__.py
/testbed/django/apps/config.py
/testbed/django/apps/registry.py
/testbed/django/conf/__init__.py
/testbed/django/conf/global_settings.py
/testbed/django/conf/locale/__init__.py
/testbed/django/conf/locale/ar/__init__.py
/testbed/django/conf/locale/ar/formats.py
/testbed/django/conf/locale/ar_DZ/__init__.py
/testbed/django/conf/locale/ar_DZ/formats.py
/testbed/django/conf/locale/az/__init__.py
/testbed/django/conf/locale/az/formats.py
/testbed/django/conf/locale/bg/__init__.py
/testbed/django/conf/locale/bg/formats.py
/testbed/django/conf/locale/bn/__init__.py
/testbed/django/conf/locale/bn/formats.py
/testbed/django/conf/locale/bs/__init__.py
/testbed/django/conf/locale/bs/formats.py
/testbed/django/conf/locale/ca/__init__.py
/testbed/django/conf/locale/ca/formats.py
/testbed/django/conf/locale/cs/__init__.py
/testbed/django/conf/locale/cs/formats.py
/testbed/django/conf/locale/cy/__init__.py
/testbed/django/conf/locale/cy/formats.py
/testbed/django/conf/locale/da/__init__.py
/testbed/django/conf/locale/da/formats.py
/testbed/django/conf/locale/de/__init__.py
/testbed/django/conf/locale/de/formats.py
/testbed/django/conf/locale/de_CH/__init__.py
/testbed/django/conf/locale/de_CH/formats.py
/testbed/django/conf/locale/el/__init__.py
/testbed/django/conf/locale/el/formats.py
/testbed/django/conf/locale/en/__init__.py
/testbed/django/conf/locale/en/formats.py
/testbed/django/conf/locale/en_AU/__init__.py
/testbed/django/conf/locale/en_AU/formats.py
/testbed/django/conf/locale/en_GB/__init__.py
/testbed/django/conf/locale/en_GB/formats.py
/testbed/django/conf/locale/eo/__init__.py
/testbed/django/conf/locale/eo/formats.py
/testbed/django/conf/locale/es/__init__.py
/testbed/django/conf/locale/es/formats.py
/testbed/django/conf/locale/es_AR/__init__.py
/testbed/django/conf/locale/es_AR/formats.py
/testbed/django/conf/locale/es_CO/__init__.py
/testbed/django/conf/locale/es_CO/formats.py
/testbed/django/conf/locale/es_MX/__init__.py
/testbed/django/conf/locale/es_MX/formats.py
/testbed/django/conf/locale/es_NI/__init__.py
/testbed/django/conf/locale/es_NI/formats.py
/testbed/django/conf/locale/es_PR/__init__.py
/testbed/django/conf/locale/es_PR/formats.py
/testbed/django/conf/locale/et/__init__.py
/testbed/django/conf/locale/et/formats.py
/testbed/django/conf/locale/eu/__init__.py
/testbed/django/conf/locale/eu/formats.py
/testbed/django/conf/locale/fa/__init__.py
/testbed/django/conf/locale/fa/formats.py
/testbed/django/conf/locale/fi/__init__.py
/testbed/django/conf/locale/fi/formats.py
/testbed/django/conf/locale/fr/__init__.py
/testbed/django/conf/locale/fr/formats.py
/testbed/django/conf/locale/fy/__init__.py
/testbed/django/conf/locale/fy/formats.py
/testbed/django/conf/locale/ga/__init__.py
/testbed/django/conf/locale/ga/formats.py
/testbed/django/conf/locale/gd/__init__.py
/testbed/django/conf/locale/gd/formats.py
/testbed/django/conf/locale/gl/__init__.py
/testbed/django/conf/locale/gl/formats.py
/testbed/django/conf/locale/he/__init__.py
/testbed/django/conf/locale/he/formats.py
/testbed/django/conf/locale/hi/__init__.py
/testbed/django/conf/locale/hi/formats.py
/testbed/django/conf/locale/hr/__init__.py
/testbed/django/conf/locale/hr/formats.py
/testbed/django/conf/locale/hu/__init__.py
/testbed/django/conf/locale/hu/formats.py
/testbed/django/conf/locale/id/__init__.py
/testbed/django/conf/locale/id/formats.py
/testbed/django/conf/locale/ig/__init__.py
/testbed/django/conf/locale/ig/formats.py
/testbed/django/conf/locale/is/__init__.py
/testbed/django/conf/locale/is/formats.py
/testbed/django/conf/locale/it/__init__.py
/testbed/django/conf/locale/it/formats.py
/testbed/django/conf/locale/ja/__init__.py
/testbed/django/conf/locale/ja/formats.py
/testbed/django/conf/locale/ka/__init__.py
/testbed/django/conf/locale/ka/formats.py
/testbed/django/conf/locale/km/__init__.py
/testbed/django/conf/locale/km/formats.py
/testbed/django/conf/locale/kn/__init__.py
/testbed/django/conf/locale/kn/formats.py
/testbed/django/conf/locale/ko/__init__.py
/testbed/django/conf/locale/ko/formats.py
/testbed/django/conf/locale/ky/__init__.py
/testbed/django/conf/locale/ky/formats.py
/testbed/django/conf/locale/lt/__init__.py
/testbed/django/conf/locale/lt/formats.py
/testbed/django/conf/locale/lv/__init__.py
/testbed/django/conf/locale/lv/formats.py
/testbed/django/conf/locale/mk/__init__.py
/testbed/django/conf/locale/mk/formats.py
/testbed/django/conf/locale/ml/__init__.py
/testbed/django/conf/locale/ml/formats.py
/testbed/django/conf/locale/mn/__init__.py
/testbed/django/conf/locale/mn/formats.py
/testbed/django/conf/locale/nb/__init__.py
/testbed/django/conf/locale/nb/formats.py
/testbed/django/conf/locale/nl/__init__.py
/testbed/django/conf/locale/nl/formats.py
/testbed/django/conf/locale/nn/__init__.py
/testbed/django/conf/locale/nn/formats.py
/testbed/django/conf/locale/pl/__init__.py
/testbed/django/conf/locale/pl/formats.py
/testbed/django/conf/locale/pt/__init__.py
/testbed/django/conf/locale/pt/formats.py
/testbed/django/conf/locale/pt_BR/__init__.py
/testbed/django/conf/locale/pt_BR/formats.py
/testbed/django/conf/locale/ro/__init__.py
/testbed/django/conf/locale/ro/formats.py
/testbed/django/conf/locale/ru/__init__.py
/testbed/django/conf/locale/ru/formats.py
/testbed/django/conf/locale/sk/__init__.py
/testbed/django/conf/locale/sk/formats.py
/testbed/django/conf/locale/sl/__init__.py
/testbed/django/conf/locale/sl/formats.py
/testbed/django/conf/locale/sq/__init__.py
/testbed/django/conf/locale/sq/formats.py
/testbed/django/conf/locale/sr/__init__.py
/testbed/django/conf/locale/sr/formats.py
/testbed/django/conf/locale/sr_Latn/__init__.py
/testbed/django/conf/locale/sr_Latn/formats.py
/testbed/django/conf/locale/sv/__init__.py
/testbed/django/conf/locale/sv/formats.py
/testbed/django/conf/locale/ta/__init__.py
/testbed/django/conf/locale/ta/formats.py
/testbed/django/conf/locale/te/__init__.py
/testbed/django/conf/locale/te/formats.py
/testbed/django/conf/locale/tg/__init__.py
/testbed/django/conf/locale/tg/formats.py
/testbed/django/conf/locale/th/__init__.py
/testbed/django/conf/locale/th/formats.py
/testbed/django/conf/locale/tk/__init__.py
/testbed/django/conf/locale/tk/formats.py
/testbed/django/conf/locale/tr/__init__.py
/testbed/django/conf/locale/tr/formats.py
/testbed/django/conf/locale/uk/__init__.py
/testbed/django/conf/locale/uk/formats.py
/testbed/django/conf/locale/uz/__init__.py
/testbed/django/conf/locale/uz/formats.py
/testbed/django/conf/locale/vi/__init__.py
/testbed/django/conf/locale/vi/formats.py
/testbed/django/conf/locale/zh_Hans/__init__.py
/testbed/django/conf/locale/zh_Hans/formats.py
/testbed/django/conf/locale/zh_Hant/__init__.py
/testbed/django/conf/locale/zh_Hant/formats.py
/testbed/django/conf/urls/__init__.py
/testbed/django/conf/urls/i18n.py
/testbed/django/conf/urls/static.py
/testbed/django/contrib/__init__.py
/testbed/django/contrib/admin/__init__.py
/testbed/django/contrib/admin/actions.py
/testbed/django/contrib/admin/apps.py
/testbed/django/contrib/admin/checks.py
/testbed/django/contrib/admin/decorators.py
/testbed/django/contrib/admin/exceptions.py
/testbed/django/contrib/admin/filters.py
/testbed/django/contrib/admin/forms.py
/testbed/django/contrib/admin/helpers.py
/testbed/django/contrib/admin/migrations/0001_initial.py
/testbed/django/contrib/admin/migrations/0002_logentry_remove_auto_add.py
/testbed/django/contrib/admin/migrations/0003_logentry_add_action_flag_choices.py
/testbed/django/contrib/admin/migrations/__init__.py
/testbed/django/contrib/admin/models.py
/testbed/django/contrib/admin/options.py
/testbed/django/contrib/admin/sites.py
/testbed/django/contrib/admin/templatetags/__init__.py
/testbed/django/contrib/admin/templatetags/admin_list.py
/testbed/django/contrib/admin/templatetags/admin_modify.py
/testbed/django/contrib/admin/templatetags/admin_urls.py
/testbed/django/contrib/admin/templatetags/base.py
/testbed/django/contrib/admin/templatetags/log.py
/testbed/django/contrib/admin/tests.py
/testbed/django/contrib/admin/utils.py
/testbed/django/contrib/admin/views/__init__.py
/testbed/django/contrib/admin/views/autocomplete.py
/testbed/django/contrib/admin/views/decorators.py
/testbed/django/contrib/admin/views/main.py
/testbed/django/contrib/admin/widgets.py
/testbed/django/contrib/admindocs/__init__.py
/testbed/django/contrib/admindocs/apps.py
/testbed/django/contrib/admindocs/middleware.py
/testbed/django/contrib/admindocs/urls.py
/testbed/django/contrib/admindocs/utils.py
/testbed/django/contrib/admindocs/views.py
/testbed/django/contrib/auth/__init__.py
/testbed/django/contrib/auth/admin.py
/testbed/django/contrib/auth/apps.py
/testbed/django/contrib/auth/backends.py
/testbed/django/contrib/auth/base_user.py
/testbed/django/contrib/auth/checks.py
/testbed/django/contrib/auth/context_processors.py
/testbed/django/contrib/auth/decorators.py
/testbed/django/contrib/auth/forms.py
/testbed/django/contrib/auth/handlers/__init__.py
/testbed/django/contrib/auth/handlers/modwsgi.py
/testbed/django/contrib/auth/hashers.py
/testbed/django/contrib/auth/management/__init__.py
/testbed/django/contrib/auth/management/commands/__init__.py
/testbed/django/contrib/auth/management/commands/changepassword.py
/testbed/django/contrib/auth/management/commands/createsuperuser.py
/testbed/django/contrib/auth/middleware.py
/testbed/django/contrib/auth/migrations/0001_initial.py
/testbed/django/contrib/auth/migrations/0002_alter_permission_name_max_length.py
/testbed/django/contrib/auth/migrations/0003_alter_user_email_max_length.py
/testbed/django/contrib/auth/migrations/0004_alter_user_username_opts.py
/testbed/django/contrib/auth/migrations/0005_alter_user_last_login_null.py
/testbed/django/contrib/auth/migrations/0006_require_contenttypes_0002.py
/testbed/django/contrib/auth/migrations/0007_alter_validators_add_error_messages.py
/testbed/django/contrib/auth/migrations/0008_alter_user_username_max_length.py
/testbed/django/contrib/auth/migrations/0009_alter_user_last_name_max_length.py
/testbed/django/contrib/auth/migrations/0010_alter_group_name_max_length.py
/testbed/django/contrib/auth/migrations/0011_update_proxy_permissions.py
/testbed/django/contrib/auth/migrations/0012_alter_user_first_name_max_length.py
/testbed/django/contrib/auth/migrations/__init__.py
/testbed/django/contrib/auth/mixins.py
/testbed/django/contrib/auth/models.py
/testbed/django/contrib/auth/password_validation.py
/testbed/django/contrib/auth/signals.py
/testbed/django/contrib/auth/tokens.py
/testbed/django/contrib/auth/urls.py
/testbed/django/contrib/auth/validators.py
/testbed/django/contrib/auth/views.py
/testbed/django/contrib/contenttypes/__init__.py
/testbed/django/contrib/contenttypes/admin.py
/testbed/django/contrib/contenttypes/apps.py
/testbed/django/contrib/contenttypes/checks.py
/testbed/django/contrib/contenttypes/fields.py
/testbed/django/contrib/contenttypes/forms.py
/testbed/django/contrib/contenttypes/management/__init__.py
/testbed/django/contrib/contenttypes/management/commands/__init__.py
/testbed/django/contrib/contenttypes/management/commands/remove_stale_contenttypes.py
/testbed/django/contrib/contenttypes/migrations/0001_initial.py
/testbed/django/contrib/contenttypes/migrations/0002_remove_content_type_name.py
/testbed/django/contrib/contenttypes/migrations/__init__.py
/testbed/django/contrib/contenttypes/models.py
/testbed/django/contrib/contenttypes/views.py
/testbed/django/contrib/flatpages/__init__.py
/testbed/django/contrib/flatpages/admin.py
/testbed/django/contrib/flatpages/apps.py
/testbed/django/contrib/flatpages/forms.py
/testbed/django/contrib/flatpages/middleware.py
/testbed/django/contrib/flatpages/migrations/0001_initial.py
/testbed/django/contrib/flatpages/migrations/__init__.py
/testbed/django/contrib/flatpages/models.py
/testbed/django/contrib/flatpages/sitemaps.py
/testbed/django/contrib/flatpages/templatetags/__init__.py
/testbed/django/contrib/flatpages/templatetags/flatpages.py
/testbed/django/contrib/flatpages/urls.py
/testbed/django/contrib/flatpages/views.py
/testbed/django/contrib/gis/__init__.py
/testbed/django/contrib/gis/admin/__init__.py
/testbed/django/contrib/gis/admin/options.py
/testbed/django/contrib/gis/admin/widgets.py
/testbed/django/contrib/gis/apps.py
/testbed/django/contrib/gis/db/__init__.py
/testbed/django/contrib/gis/db/backends/__init__.py
/testbed/django/contrib/gis/db/backends/base/__init__.py
/testbed/django/contrib/gis/db/backends/base/adapter.py
/testbed/django/contrib/gis/db/backends/base/features.py
/testbed/django/contrib/gis/db/backends/base/models.py
/testbed/django/contrib/gis/db/backends/base/operations.py
/testbed/django/contrib/gis/db/backends/mysql/__init__.py
/testbed/django/contrib/gis/db/backends/mysql/base.py
/testbed/django/contrib/gis/db/backends/mysql/features.py
/testbed/django/contrib/gis/db/backends/mysql/introspection.py
/testbed/django/contrib/gis/db/backends/mysql/operations.py
/testbed/django/contrib/gis/db/backends/mysql/schema.py
/testbed/django/contrib/gis/db/backends/oracle/__init__.py
/testbed/django/contrib/gis/db/backends/oracle/adapter.py
/testbed/django/contrib/gis/db/backends/oracle/base.py
/testbed/django/contrib/gis/db/backends/oracle/features.py
/testbed/django/contrib/gis/db/backends/oracle/introspection.py
/testbed/django/contrib/gis/db/backends/oracle/models.py
/testbed/django/contrib/gis/db/backends/oracle/operations.py
/testbed/django/contrib/gis/db/backends/oracle/schema.py
/testbed/django/contrib/gis/db/backends/postgis/__init__.py
/testbed/django/contrib/gis/db/backends/postgis/adapter.py
/testbed/django/contrib/gis/db/backends/postgis/base.py
/testbed/django/contrib/gis/db/backends/postgis/const.py
/testbed/django/contrib/gis/db/backends/postgis/features.py
/testbed/django/contrib/gis/db/backends/postgis/introspection.py
/testbed/django/contrib/gis/db/backends/postgis/models.py
/testbed/django/contrib/gis/db/backends/postgis/operations.py
/testbed/django/contrib/gis/db/backends/postgis/pgraster.py
/testbed/django/contrib/gis/db/backends/postgis/schema.py
/testbed/django/contrib/gis/db/backends/spatialite/__init__.py
/testbed/django/contrib/gis/db/backends/spatialite/adapter.py
/testbed/django/contrib/gis/db/backends/spatialite/base.py
/testbed/django/contrib/gis/db/backends/spatialite/client.py
/testbed/django/contrib/gis/db/backends/spatialite/features.py
/testbed/django/contrib/gis/db/backends/spatialite/introspection.py
/testbed/django/contrib/gis/db/backends/spatialite/models.py
/testbed/django/contrib/gis/db/backends/spatialite/operations.py
/testbed/django/contrib/gis/db/backends/spatialite/schema.py
/testbed/django/contrib/gis/db/backends/utils.py
/testbed/django/contrib/gis/db/models/__init__.py
/testbed/django/contrib/gis/db/models/aggregates.py
/testbed/django/contrib/gis/db/models/fields.py
/testbed/django/contrib/gis/db/models/functions.py
/testbed/django/contrib/gis/db/models/lookups.py
/testbed/django/contrib/gis/db/models/proxy.py
/testbed/django/contrib/gis/db/models/sql/__init__.py
/testbed/django/contrib/gis/db/models/sql/conversion.py
/testbed/django/contrib/gis/feeds.py
/testbed/django/contrib/gis/forms/__init__.py
/testbed/django/contrib/gis/forms/fields.py
/testbed/django/contrib/gis/forms/widgets.py
/testbed/django/contrib/gis/gdal/__init__.py
/testbed/django/contrib/gis/gdal/base.py
/testbed/django/contrib/gis/gdal/datasource.py
/testbed/django/contrib/gis/gdal/driver.py
/testbed/django/contrib/gis/gdal/envelope.py
/testbed/django/contrib/gis/gdal/error.py
/testbed/django/contrib/gis/gdal/feature.py
/testbed/django/contrib/gis/gdal/field.py
/testbed/django/contrib/gis/gdal/geometries.py
/testbed/django/contrib/gis/gdal/geomtype.py
/testbed/django/contrib/gis/gdal/layer.py
/testbed/django/contrib/gis/gdal/libgdal.py
/testbed/django/contrib/gis/gdal/prototypes/__init__.py
/testbed/django/contrib/gis/gdal/prototypes/ds.py
/testbed/django/contrib/gis/gdal/prototypes/errcheck.py
/testbed/django/contrib/gis/gdal/prototypes/generation.py
/testbed/django/contrib/gis/gdal/prototypes/geom.py
/testbed/django/contrib/gis/gdal/prototypes/raster.py
/testbed/django/contrib/gis/gdal/prototypes/srs.py
/testbed/django/contrib/gis/gdal/raster/__init__.py
/testbed/django/contrib/gis/gdal/raster/band.py
/testbed/django/contrib/gis/gdal/raster/base.py
/testbed/django/contrib/gis/gdal/raster/const.py
/testbed/django/contrib/gis/gdal/raster/source.py
/testbed/django/contrib/gis/gdal/srs.py
/testbed/django/contrib/gis/geoip2/__init__.py
/testbed/django/contrib/gis/geoip2/base.py
/testbed/django/contrib/gis/geoip2/resources.py
/testbed/django/contrib/gis/geometry.py
/testbed/django/contrib/gis/geos/__init__.py
/testbed/django/contrib/gis/geos/base.py
/testbed/django/contrib/gis/geos/collections.py
/testbed/django/contrib/gis/geos/coordseq.py
/testbed/django/contrib/gis/geos/error.py
/testbed/django/contrib/gis/geos/factory.py
/testbed/django/contrib/gis/geos/geometry.py
/testbed/django/contrib/gis/geos/io.py
/testbed/django/contrib/gis/geos/libgeos.py
/testbed/django/contrib/gis/geos/linestring.py
/testbed/django/contrib/gis/geos/mutable_list.py
/testbed/django/contrib/gis/geos/point.py
/testbed/django/contrib/gis/geos/polygon.py
/testbed/django/contrib/gis/geos/prepared.py
/testbed/django/contrib/gis/geos/prototypes/__init__.py
/testbed/django/contrib/gis/geos/prototypes/coordseq.py
/testbed/django/contrib/gis/geos/prototypes/errcheck.py
/testbed/django/contrib/gis/geos/prototypes/geom.py
/testbed/django/contrib/gis/geos/prototypes/io.py
/testbed/django/contrib/gis/geos/prototypes/misc.py
/testbed/django/contrib/gis/geos/prototypes/predicates.py
/testbed/django/contrib/gis/geos/prototypes/prepared.py
/testbed/django/contrib/gis/geos/prototypes/threadsafe.py
/testbed/django/contrib/gis/geos/prototypes/topology.py
/testbed/django/contrib/gis/management/__init__.py
/testbed/django/contrib/gis/management/commands/__init__.py
/testbed/django/contrib/gis/management/commands/inspectdb.py
/testbed/django/contrib/gis/management/commands/ogrinspect.py
/testbed/django/contrib/gis/measure.py
/testbed/django/contrib/gis/ptr.py
/testbed/django/contrib/gis/serializers/__init__.py
/testbed/django/contrib/gis/serializers/geojson.py
/testbed/django/contrib/gis/shortcuts.py
/testbed/django/contrib/gis/sitemaps/__init__.py
/testbed/django/contrib/gis/sitemaps/kml.py
/testbed/django/contrib/gis/sitemaps/views.py
/testbed/django/contrib/gis/utils/__init__.py
/testbed/django/contrib/gis/utils/layermapping.py
/testbed/django/contrib/gis/utils/ogrinfo.py
/testbed/django/contrib/gis/utils/ogrinspect.py
/testbed/django/contrib/gis/utils/srs.py
/testbed/django/contrib/gis/views.py
/testbed/django/contrib/humanize/__init__.py
/testbed/django/contrib/humanize/apps.py
/testbed/django/contrib/humanize/templatetags/__init__.py
/testbed/django/contrib/humanize/templatetags/humanize.py
/testbed/django/contrib/messages/__init__.py
/testbed/django/contrib/messages/api.py
/testbed/django/contrib/messages/apps.py
/testbed/django/contrib/messages/constants.py
/testbed/django/contrib/messages/context_processors.py
/testbed/django/contrib/messages/middleware.py
/testbed/django/contrib/messages/storage/__init__.py
/testbed/django/contrib/messages/storage/base.py
/testbed/django/contrib/messages/storage/cookie.py
/testbed/django/contrib/messages/storage/fallback.py
/testbed/django/contrib/messages/storage/session.py
/testbed/django/contrib/messages/utils.py
/testbed/django/contrib/messages/views.py
/testbed/django/contrib/postgres/__init__.py
/testbed/django/contrib/postgres/aggregates/__init__.py
/testbed/django/contrib/postgres/aggregates/general.py
/testbed/django/contrib/postgres/aggregates/mixins.py
/testbed/django/contrib/postgres/aggregates/statistics.py
/testbed/django/contrib/postgres/apps.py
/testbed/django/contrib/postgres/constraints.py
/testbed/django/contrib/postgres/fields/__init__.py
/testbed/django/contrib/postgres/fields/array.py
/testbed/django/contrib/postgres/fields/citext.py
/testbed/django/contrib/postgres/fields/hstore.py
/testbed/django/contrib/postgres/fields/jsonb.py
/testbed/django/contrib/postgres/fields/ranges.py
/testbed/django/contrib/postgres/fields/utils.py
/testbed/django/contrib/postgres/forms/__init__.py
/testbed/django/contrib/postgres/forms/array.py
/testbed/django/contrib/postgres/forms/hstore.py
/testbed/django/contrib/postgres/forms/ranges.py
/testbed/django/contrib/postgres/functions.py
/testbed/django/contrib/postgres/indexes.py
/testbed/django/contrib/postgres/lookups.py
/testbed/django/contrib/postgres/operations.py
/testbed/django/contrib/postgres/search.py
/testbed/django/contrib/postgres/serializers.py
/testbed/django/contrib/postgres/signals.py
/testbed/django/contrib/postgres/utils.py
/testbed/django/contrib/postgres/validators.py
/testbed/django/contrib/redirects/__init__.py
/testbed/django/contrib/redirects/admin.py
/testbed/django/contrib/redirects/apps.py
/testbed/django/contrib/redirects/middleware.py
/testbed/django/contrib/redirects/migrations/0001_initial.py
/testbed/django/contrib/redirects/migrations/0002_alter_redirect_new_path_help_text.py
/testbed/django/contrib/redirects/migrations/__init__.py
/testbed/django/contrib/redirects/models.py
/testbed/django/contrib/sessions/__init__.py
/testbed/django/contrib/sessions/apps.py
/testbed/django/contrib/sessions/backends/__init__.py
/testbed/django/contrib/sessions/backends/base.py
/testbed/django/contrib/sessions/backends/cache.py
/testbed/django/contrib/sessions/backends/cached_db.py
/testbed/django/contrib/sessions/backends/db.py
/testbed/django/contrib/sessions/backends/file.py
/testbed/django/contrib/sessions/backends/signed_cookies.py
/testbed/django/contrib/sessions/base_session.py
/testbed/django/contrib/sessions/exceptions.py
/testbed/django/contrib/sessions/management/__init__.py
/testbed/django/contrib/sessions/management/commands/__init__.py
/testbed/django/contrib/sessions/management/commands/clearsessions.py
/testbed/django/contrib/sessions/middleware.py
/testbed/django/contrib/sessions/migrations/0001_initial.py
/testbed/django/contrib/sessions/migrations/__init__.py
/testbed/django/contrib/sessions/models.py
/testbed/django/contrib/sessions/serializers.py
/testbed/django/contrib/sitemaps/__init__.py
/testbed/django/contrib/sitemaps/apps.py
/testbed/django/contrib/sitemaps/management/__init__.py
/testbed/django/contrib/sitemaps/management/commands/__init__.py
/testbed/django/contrib/sitemaps/management/commands/ping_google.py
/testbed/django/contrib/sitemaps/views.py
/testbed/django/contrib/sites/__init__.py
/testbed/django/contrib/sites/admin.py
/testbed/django/contrib/sites/apps.py
/testbed/django/contrib/sites/checks.py
/testbed/django/contrib/sites/management.py
/testbed/django/contrib/sites/managers.py
/testbed/django/contrib/sites/middleware.py
/testbed/django/contrib/sites/migrations/0001_initial.py
/testbed/django/contrib/sites/migrations/0002_alter_domain_unique.py
/testbed/django/contrib/sites/migrations/__init__.py
/testbed/django/contrib/sites/models.py
/testbed/django/contrib/sites/requests.py
/testbed/django/contrib/sites/shortcuts.py
/testbed/django/contrib/staticfiles/__init__.py
/testbed/django/contrib/staticfiles/apps.py
/testbed/django/contrib/staticfiles/checks.py
/testbed/django/contrib/staticfiles/finders.py
/testbed/django/contrib/staticfiles/handlers.py
/testbed/django/contrib/staticfiles/management/__init__.py
/testbed/django/contrib/staticfiles/management/commands/__init__.py
/testbed/django/contrib/staticfiles/management/commands/collectstatic.py
/testbed/django/contrib/staticfiles/management/commands/findstatic.py
/testbed/django/contrib/staticfiles/management/commands/runserver.py
/testbed/django/contrib/staticfiles/storage.py
/testbed/django/contrib/staticfiles/testing.py
/testbed/django/contrib/staticfiles/urls.py
/testbed/django/contrib/staticfiles/utils.py
/testbed/django/contrib/staticfiles/views.py
/testbed/django/contrib/syndication/__init__.py
/testbed/django/contrib/syndication/apps.py
/testbed/django/contrib/syndication/views.py
/testbed/django/core/__init__.py
/testbed/django/core/asgi.py
/testbed/django/core/cache/__init__.py
/testbed/django/core/cache/backends/__init__.py
/testbed/django/core/cache/backends/base.py
/testbed/django/core/cache/backends/db.py
/testbed/django/core/cache/backends/dummy.py
/testbed/django/core/cache/backends/filebased.py
/testbed/django/core/cache/backends/locmem.py
/testbed/django/core/cache/backends/memcached.py
/testbed/django/core/cache/utils.py
/testbed/django/core/checks/__init__.py
/testbed/django/core/checks/async_checks.py
/testbed/django/core/checks/caches.py
/testbed/django/core/checks/compatibility/__init__.py
/testbed/django/core/checks/compatibility/django_4_0.py
/testbed/django/core/checks/database.py
/testbed/django/core/checks/files.py
/testbed/django/core/checks/messages.py
/testbed/django/core/checks/model_checks.py
/testbed/django/core/checks/registry.py
/testbed/django/core/checks/security/__init__.py
/testbed/django/core/checks/security/base.py
/testbed/django/core/checks/security/csrf.py
/testbed/django/core/checks/security/sessions.py
/testbed/django/core/checks/templates.py
/testbed/django/core/checks/translation.py
/testbed/django/core/checks/urls.py
/testbed/django/core/exceptions.py
/testbed/django/core/files/__init__.py
/testbed/django/core/files/base.py
/testbed/django/core/files/images.py
/testbed/django/core/files/locks.py
/testbed/django/core/files/move.py
/testbed/django/core/files/storage.py
/testbed/django/core/files/temp.py
/testbed/django/core/files/uploadedfile.py
/testbed/django/core/files/uploadhandler.py
/testbed/django/core/files/utils.py
/testbed/django/core/handlers/__init__.py
/testbed/django/core/handlers/asgi.py
/testbed/django/core/handlers/base.py
/testbed/django/core/handlers/exception.py
/testbed/django/core/handlers/wsgi.py
/testbed/django/core/mail/__init__.py
/testbed/django/core/mail/backends/__init__.py
/testbed/django/core/mail/backends/base.py
/testbed/django/core/mail/backends/console.py
/testbed/django/core/mail/backends/dummy.py
/testbed/django/core/mail/backends/filebased.py
/testbed/django/core/mail/backends/locmem.py
/testbed/django/core/mail/backends/smtp.py
/testbed/django/core/mail/message.py
/testbed/django/core/mail/utils.py
/testbed/django/core/management/__init__.py
/testbed/django/core/management/base.py
/testbed/django/core/management/color.py
/testbed/django/core/management/commands/__init__.py
/testbed/django/core/management/commands/check.py
/testbed/django/core/management/commands/compilemessages.py
/testbed/django/core/management/commands/createcachetable.py
/testbed/django/core/management/commands/dbshell.py
/testbed/django/core/management/commands/diffsettings.py
/testbed/django/core/management/commands/dumpdata.py
/testbed/django/core/management/commands/flush.py
/testbed/django/core/management/commands/inspectdb.py
/testbed/django/core/management/commands/loaddata.py
/testbed/django/core/management/commands/makemessages.py
/testbed/django/core/management/commands/makemigrations.py
/testbed/django/core/management/commands/migrate.py
/testbed/django/core/management/commands/runserver.py
/testbed/django/core/management/commands/sendtestemail.py
/testbed/django/core/management/commands/shell.py
/testbed/django/core/management/commands/showmigrations.py
/testbed/django/core/management/commands/sqlflush.py
/testbed/django/core/management/commands/sqlmigrate.py
/testbed/django/core/management/commands/sqlsequencereset.py
/testbed/django/core/management/commands/squashmigrations.py
/testbed/django/core/management/commands/startapp.py
/testbed/django/core/management/commands/startproject.py
/testbed/django/core/management/commands/test.py
/testbed/django/core/management/commands/testserver.py
/testbed/django/core/management/sql.py
/testbed/django/core/management/templates.py
/testbed/django/core/management/utils.py
/testbed/django/core/paginator.py
/testbed/django/core/serializers/__init__.py
/testbed/django/core/serializers/base.py
/testbed/django/core/serializers/json.py
/testbed/django/core/serializers/jsonl.py
/testbed/django/core/serializers/python.py
/testbed/django/core/serializers/pyyaml.py
/testbed/django/core/serializers/xml_serializer.py
/testbed/django/core/servers/__init__.py
/testbed/django/core/servers/basehttp.py
/testbed/django/core/signals.py
/testbed/django/core/signing.py
/testbed/django/core/validators.py
/testbed/django/core/wsgi.py
/testbed/django/db/__init__.py
/testbed/django/db/backends/__init__.py
/testbed/django/db/backends/base/__init__.py
/testbed/django/db/backends/base/base.py
/testbed/django/db/backends/base/client.py
/testbed/django/db/backends/base/creation.py
/testbed/django/db/backends/base/features.py
/testbed/django/db/backends/base/introspection.py
/testbed/django/db/backends/base/operations.py
/testbed/django/db/backends/base/schema.py
/testbed/django/db/backends/base/validation.py
/testbed/django/db/backends/ddl_references.py
/testbed/django/db/backends/dummy/__init__.py
/testbed/django/db/backends/dummy/base.py
/testbed/django/db/backends/dummy/features.py
/testbed/django/db/backends/mysql/__init__.py
/testbed/django/db/backends/mysql/base.py
/testbed/django/db/backends/mysql/client.py
/testbed/django/db/backends/mysql/compiler.py
/testbed/django/db/backends/mysql/creation.py
/testbed/django/db/backends/mysql/features.py
/testbed/django/db/backends/mysql/introspection.py
/testbed/django/db/backends/mysql/operations.py
/testbed/django/db/backends/mysql/schema.py
/testbed/django/db/backends/mysql/validation.py
/testbed/django/db/backends/oracle/__init__.py
/testbed/django/db/backends/oracle/base.py
/testbed/django/db/backends/oracle/client.py
/testbed/django/db/backends/oracle/creation.py
/testbed/django/db/backends/oracle/features.py
/testbed/django/db/backends/oracle/functions.py
/testbed/django/db/backends/oracle/introspection.py
/testbed/django/db/backends/oracle/operations.py
/testbed/django/db/backends/oracle/schema.py
/testbed/django/db/backends/oracle/utils.py
/testbed/django/db/backends/oracle/validation.py
/testbed/django/db/backends/postgresql/__init__.py
/testbed/django/db/backends/postgresql/base.py
/testbed/django/db/backends/postgresql/client.py
/testbed/django/db/backends/postgresql/creation.py
/testbed/django/db/backends/postgresql/features.py
/testbed/django/db/backends/postgresql/introspection.py
/testbed/django/db/backends/postgresql/operations.py
/testbed/django/db/backends/postgresql/schema.py
/testbed/django/db/backends/signals.py
/testbed/django/db/backends/sqlite3/__init__.py
/testbed/django/db/backends/sqlite3/base.py
/testbed/django/db/backends/sqlite3/client.py
/testbed/django/db/backends/sqlite3/creation.py
/testbed/django/db/backends/sqlite3/features.py
/testbed/django/db/backends/sqlite3/introspection.py
/testbed/django/db/backends/sqlite3/operations.py
/testbed/django/db/backends/sqlite3/schema.py
/testbed/django/db/backends/utils.py
/testbed/django/db/migrations/__init__.py
/testbed/django/db/migrations/autodetector.py
/testbed/django/db/migrations/exceptions.py
/testbed/django/db/migrations/executor.py
/testbed/django/db/migrations/graph.py
/testbed/django/db/migrations/loader.py
/testbed/django/db/migrations/migration.py
/testbed/django/db/migrations/operations/__init__.py
/testbed/django/db/migrations/operations/base.py
/testbed/django/db/migrations/operations/fields.py
/testbed/django/db/migrations/operations/models.py
/testbed/django/db/migrations/operations/special.py
/testbed/django/db/migrations/operations/utils.py
/testbed/django/db/migrations/optimizer.py
/testbed/django/db/migrations/questioner.py
/testbed/django/db/migrations/recorder.py
/testbed/django/db/migrations/serializer.py
/testbed/django/db/migrations/state.py
/testbed/django/db/migrations/utils.py
/testbed/django/db/migrations/writer.py
/testbed/django/db/models/__init__.py
/testbed/django/db/models/aggregates.py
/testbed/django/db/models/base.py
/testbed/django/db/models/constants.py
/testbed/django/db/models/constraints.py
/testbed/django/db/models/deletion.py
/testbed/django/db/models/enums.py
/testbed/django/db/models/expressions.py
/testbed/django/db/models/fields/__init__.py
/testbed/django/db/models/fields/files.py
/testbed/django/db/models/fields/json.py
/testbed/django/db/models/fields/mixins.py
/testbed/django/db/models/fields/proxy.py
/testbed/django/db/models/fields/related.py
/testbed/django/db/models/fields/related_descriptors.py
/testbed/django/db/models/fields/related_lookups.py
/testbed/django/db/models/fields/reverse_related.py
/testbed/django/db/models/functions/__init__.py
/testbed/django/db/models/functions/comparison.py
/testbed/django/db/models/functions/datetime.py
/testbed/django/db/models/functions/math.py
/testbed/django/db/models/functions/mixins.py
/testbed/django/db/models/functions/text.py
/testbed/django/db/models/functions/window.py
/testbed/django/db/models/indexes.py
/testbed/django/db/models/lookups.py
/testbed/django/db/models/manager.py
/testbed/django/db/models/options.py
/testbed/django/db/models/query.py
/testbed/django/db/models/query_utils.py
/testbed/django/db/models/signals.py
/testbed/django/db/models/sql/__init__.py
/testbed/django/db/models/sql/compiler.py
/testbed/django/db/models/sql/constants.py
/testbed/django/db/models/sql/datastructures.py
/testbed/django/db/models/sql/query.py
/testbed/django/db/models/sql/subqueries.py
/testbed/django/db/models/sql/where.py
/testbed/django/db/models/utils.py
/testbed/django/db/transaction.py
/testbed/django/db/utils.py
/testbed/django/dispatch/__init__.py
/testbed/django/dispatch/dispatcher.py
/testbed/django/forms/__init__.py
/testbed/django/forms/boundfield.py
/testbed/django/forms/fields.py
/testbed/django/forms/forms.py
/testbed/django/forms/formsets.py
/testbed/django/forms/models.py
/testbed/django/forms/renderers.py
/testbed/django/forms/utils.py
/testbed/django/forms/widgets.py
/testbed/django/http/__init__.py
/testbed/django/http/cookie.py
/testbed/django/http/multipartparser.py
/testbed/django/http/request.py
/testbed/django/http/response.py
/testbed/django/middleware/__init__.py
/testbed/django/middleware/cache.py
/testbed/django/middleware/clickjacking.py
/testbed/django/middleware/common.py
/testbed/django/middleware/csrf.py
/testbed/django/middleware/gzip.py
/testbed/django/middleware/http.py
/testbed/django/middleware/locale.py
/testbed/django/middleware/security.py
/testbed/django/shortcuts.py
/testbed/django/template/__init__.py
/testbed/django/template/autoreload.py
/testbed/django/template/backends/__init__.py
/testbed/django/template/backends/base.py
/testbed/django/template/backends/django.py
/testbed/django/template/backends/dummy.py
/testbed/django/template/backends/jinja2.py
/testbed/django/template/backends/utils.py
/testbed/django/template/base.py
/testbed/django/template/context.py
/testbed/django/template/context_processors.py
/testbed/django/template/defaultfilters.py
/testbed/django/template/defaulttags.py
/testbed/django/template/engine.py
/testbed/django/template/exceptions.py
/testbed/django/template/library.py
/testbed/django/template/loader.py
/testbed/django/template/loader_tags.py
/testbed/django/template/loaders/__init__.py
/testbed/django/template/loaders/app_directories.py
/testbed/django/template/loaders/base.py
/testbed/django/template/loaders/cached.py
/testbed/django/template/loaders/filesystem.py
/testbed/django/template/loaders/locmem.py
/testbed/django/template/response.py
/testbed/django/template/smartif.py
/testbed/django/template/utils.py
/testbed/django/templatetags/__init__.py
/testbed/django/templatetags/cache.py
/testbed/django/templatetags/i18n.py
/testbed/django/templatetags/l10n.py
/testbed/django/templatetags/static.py
/testbed/django/templatetags/tz.py
/testbed/django/test/__init__.py
/testbed/django/test/client.py
/testbed/django/test/html.py
/testbed/django/test/runner.py
/testbed/django/test/selenium.py
/testbed/django/test/signals.py
/testbed/django/test/testcases.py
/testbed/django/test/utils.py
/testbed/django/urls/__init__.py
/testbed/django/urls/base.py
/testbed/django/urls/conf.py
/testbed/django/urls/converters.py
/testbed/django/urls/exceptions.py
/testbed/django/urls/resolvers.py
/testbed/django/urls/utils.py
/testbed/django/utils/__init__.py
/testbed/django/utils/_os.py
/testbed/django/utils/archive.py
/testbed/django/utils/asyncio.py
/testbed/django/utils/autoreload.py
/testbed/django/utils/baseconv.py
/testbed/django/utils/cache.py
/testbed/django/utils/connection.py
/testbed/django/utils/crypto.py
/testbed/django/utils/datastructures.py
/testbed/django/utils/dateformat.py
/testbed/django/utils/dateparse.py
/testbed/django/utils/dates.py
/testbed/django/utils/datetime_safe.py
/testbed/django/utils/deconstruct.py
/testbed/django/utils/decorators.py
/testbed/django/utils/deprecation.py
/testbed/django/utils/duration.py
/testbed/django/utils/encoding.py
/testbed/django/utils/feedgenerator.py
/testbed/django/utils/formats.py
/testbed/django/utils/functional.py
/testbed/django/utils/hashable.py
/testbed/django/utils/html.py
/testbed/django/utils/http.py
/testbed/django/utils/inspect.py
/testbed/django/utils/ipv6.py
/testbed/django/utils/itercompat.py
/testbed/django/utils/jslex.py
/testbed/django/utils/log.py
/testbed/django/utils/lorem_ipsum.py
/testbed/django/utils/module_loading.py
/testbed/django/utils/numberformat.py
/testbed/django/utils/regex_helper.py
/testbed/django/utils/safestring.py
/testbed/django/utils/termcolors.py
/testbed/django/utils/text.py
/testbed/django/utils/timesince.py
/testbed/django/utils/timezone.py
/testbed/django/utils/topological_sort.py
/testbed/django/utils/translation/__init__.py
/testbed/django/utils/translation/reloader.py
/testbed/django/utils/translation/template.py
/testbed/django/utils/translation/trans_null.py
/testbed/django/utils/translation/trans_real.py
/testbed/django/utils/tree.py
/testbed/django/utils/version.py
/testbed/django/utils/xmlutils.py
/testbed/django/views/__init__.py
/testbed/django/views/csrf.py
/testbed/django/views/debug.py
/testbed/django/views/decorators/__init__.py
/testbed/django/views/decorators/cache.py
/testbed/django/views/decorators/clickjacking.py
/testbed/django/views/decorators/common.py
/testbed/django/views/decorators/csrf.py
/testbed/django/views/decorators/debug.py
/testbed/django/views/decorators/gzip.py
/testbed/django/views/decorators/http.py
/testbed/django/views/decorators/vary.py
/testbed/django/views/defaults.py
/testbed/django/views/generic/__init__.py
/testbed/django/views/generic/base.py
/testbed/django/views/generic/dates.py
/testbed/django/views/generic/detail.py
/testbed/django/views/generic/edit.py
/testbed/django/views/generic/list.py
/testbed/django/views/i18n.py
/testbed/django/views/static.py
/testbed/docs/_ext/djangodocs.py
/testbed/docs/conf.py
/testbed/scripts/manage_translations.py
/testbed/setup.py
/testbed/tests/absolute_url_overrides/__init__.py
/testbed/tests/absolute_url_overrides/tests.py
/testbed/tests/admin_autodiscover/__init__.py
/testbed/tests/admin_autodiscover/admin.py
/testbed/tests/admin_autodiscover/models.py
/testbed/tests/admin_autodiscover/tests.py
/testbed/tests/admin_changelist/__init__.py
/testbed/tests/admin_changelist/admin.py
/testbed/tests/admin_changelist/models.py
/testbed/tests/admin_changelist/test_date_hierarchy.py
/testbed/tests/admin_changelist/tests.py
/testbed/tests/admin_changelist/urls.py
/testbed/tests/admin_checks/__init__.py
/testbed/tests/admin_checks/models.py
/testbed/tests/admin_checks/tests.py
/testbed/tests/admin_custom_urls/__init__.py
/testbed/tests/admin_custom_urls/models.py
/testbed/tests/admin_custom_urls/tests.py
/testbed/tests/admin_custom_urls/urls.py
/testbed/tests/admin_default_site/__init__.py
/testbed/tests/admin_default_site/apps.py
/testbed/tests/admin_default_site/sites.py
/testbed/tests/admin_default_site/tests.py
/testbed/tests/admin_docs/__init__.py
/testbed/tests/admin_docs/models.py
/testbed/tests/admin_docs/namespace_urls.py
/testbed/tests/admin_docs/test_middleware.py
/testbed/tests/admin_docs/test_utils.py
/testbed/tests/admin_docs/test_views.py
/testbed/tests/admin_docs/tests.py
/testbed/tests/admin_docs/urls.py
/testbed/tests/admin_docs/views.py
/testbed/tests/admin_filters/__init__.py
/testbed/tests/admin_filters/models.py
/testbed/tests/admin_filters/tests.py
/testbed/tests/admin_inlines/__init__.py
/testbed/tests/admin_inlines/admin.py
/testbed/tests/admin_inlines/models.py
/testbed/tests/admin_inlines/test_templates.py
/testbed/tests/admin_inlines/tests.py
/testbed/tests/admin_inlines/urls.py
/testbed/tests/admin_ordering/__init__.py
/testbed/tests/admin_ordering/models.py
/testbed/tests/admin_ordering/tests.py
/testbed/tests/admin_registration/__init__.py
/testbed/tests/admin_registration/models.py
/testbed/tests/admin_registration/tests.py
/testbed/tests/admin_scripts/__init__.py
/testbed/tests/admin_scripts/another_app_waiting_migration/__init__.py
/testbed/tests/admin_scripts/another_app_waiting_migration/migrations/0001_initial.py
/testbed/tests/admin_scripts/another_app_waiting_migration/migrations/__init__.py
/testbed/tests/admin_scripts/another_app_waiting_migration/models.py
/testbed/tests/admin_scripts/app_raising_messages/__init__.py
/testbed/tests/admin_scripts/app_raising_messages/models.py
/testbed/tests/admin_scripts/app_raising_warning/__init__.py
/testbed/tests/admin_scripts/app_raising_warning/models.py
/testbed/tests/admin_scripts/app_waiting_migration/__init__.py
/testbed/tests/admin_scripts/app_waiting_migration/migrations/0001_initial.py
/testbed/tests/admin_scripts/app_waiting_migration/migrations/__init__.py
/testbed/tests/admin_scripts/app_waiting_migration/models.py
/testbed/tests/admin_scripts/app_with_import/__init__.py
/testbed/tests/admin_scripts/app_with_import/models.py
/testbed/tests/admin_scripts/broken_app/__init__.py
/testbed/tests/admin_scripts/broken_app/models.py
/testbed/tests/admin_scripts/complex_app/__init__.py
/testbed/tests/admin_scripts/complex_app/admin/__init__.py
/testbed/tests/admin_scripts/complex_app/admin/foo.py
/testbed/tests/admin_scripts/complex_app/management/__init__.py
/testbed/tests/admin_scripts/complex_app/management/commands/__init__.py
/testbed/tests/admin_scripts/complex_app/management/commands/duplicate.py
/testbed/tests/admin_scripts/complex_app/models/__init__.py
/testbed/tests/admin_scripts/complex_app/models/bar.py
/testbed/tests/admin_scripts/complex_app/models/foo.py
/testbed/tests/admin_scripts/configured_dynamic_settings_manage.py
/testbed/tests/admin_scripts/configured_settings_manage.py
/testbed/tests/admin_scripts/custom_templates/app_template/__init__.py
/testbed/tests/admin_scripts/custom_templates/app_template/api.py
/testbed/tests/admin_scripts/custom_templates/project_template/additional_dir/additional_file.py
/testbed/tests/admin_scripts/custom_templates/project_template/additional_dir/extra.py
/testbed/tests/admin_scripts/custom_templates/project_template/additional_dir/localized.py
/testbed/tests/admin_scripts/custom_templates/project_template/project_name/__init__.py
/testbed/tests/admin_scripts/custom_templates/project_template/project_name/settings.py
/testbed/tests/admin_scripts/management/__init__.py
/testbed/tests/admin_scripts/management/commands/__init__.py
/testbed/tests/admin_scripts/management/commands/app_command.py
/testbed/tests/admin_scripts/management/commands/base_command.py
/testbed/tests/admin_scripts/management/commands/custom_startproject.py
/testbed/tests/admin_scripts/management/commands/label_command.py
/testbed/tests/admin_scripts/management/commands/noargs_command.py
/testbed/tests/admin_scripts/simple_app/__init__.py
/testbed/tests/admin_scripts/simple_app/management/__init__.py
/testbed/tests/admin_scripts/simple_app/management/commands/__init__.py
/testbed/tests/admin_scripts/simple_app/management/commands/duplicate.py
/testbed/tests/admin_scripts/simple_app/models.py
/testbed/tests/admin_scripts/tests.py
/testbed/tests/admin_scripts/urls.py
/testbed/tests/admin_utils/__init__.py
/testbed/tests/admin_utils/admin.py
/testbed/tests/admin_utils/models.py
/testbed/tests/admin_utils/test_logentry.py
/testbed/tests/admin_utils/tests.py
/testbed/tests/admin_utils/urls.py
/testbed/tests/admin_views/__init__.py
/testbed/tests/admin_views/admin.py
/testbed/tests/admin_views/custom_has_permission_admin.py
/testbed/tests/admin_views/customadmin.py
/testbed/tests/admin_views/forms.py
/testbed/tests/admin_views/models.py
/testbed/tests/admin_views/test_actions.py
/testbed/tests/admin_views/test_adminsite.py
/testbed/tests/admin_views/test_autocomplete_view.py
/testbed/tests/admin_views/test_forms.py
/testbed/tests/admin_views/test_history_view.py
/testbed/tests/admin_views/test_multidb.py
/testbed/tests/admin_views/test_nav_sidebar.py
/testbed/tests/admin_views/test_templatetags.py
/testbed/tests/admin_views/tests.py
/testbed/tests/admin_views/urls.py
/testbed/tests/admin_views/views.py
/testbed/tests/admin_widgets/__init__.py
/testbed/tests/admin_widgets/models.py
/testbed/tests/admin_widgets/test_autocomplete_widget.py
/testbed/tests/admin_widgets/tests.py
/testbed/tests/admin_widgets/urls.py
/testbed/tests/admin_widgets/widgetadmin.py
/testbed/tests/aggregation/__init__.py
/testbed/tests/aggregation/models.py
/testbed/tests/aggregation/test_filter_argument.py
/testbed/tests/aggregation/tests.py
/testbed/tests/aggregation_regress/__init__.py
/testbed/tests/aggregation_regress/models.py
/testbed/tests/aggregation_regress/tests.py
/testbed/tests/annotations/__init__.py
/testbed/tests/annotations/models.py
/testbed/tests/annotations/tests.py
/testbed/tests/app_loading/__init__.py
/testbed/tests/app_loading/not_installed/__init__.py
/testbed/tests/app_loading/not_installed/models.py
/testbed/tests/app_loading/tests.py
/testbed/tests/apps/__init__.py
/testbed/tests/apps/apps.py
/testbed/tests/apps/explicit_default_config_app/__init__.py
/testbed/tests/apps/explicit_default_config_app/apps.py
/testbed/tests/apps/explicit_default_config_empty_apps/__init__.py
/testbed/tests/apps/explicit_default_config_empty_apps/apps.py
/testbed/tests/apps/explicit_default_config_mismatch_app/__init__.py
/testbed/tests/apps/explicit_default_config_mismatch_app/apps.py
/testbed/tests/apps/explicit_default_config_mismatch_app/not_apps.py
/testbed/tests/apps/explicit_default_config_without_apps/__init__.py
/testbed/tests/apps/models.py
/testbed/tests/apps/namespace_package_base/nsapp/apps.py
/testbed/tests/apps/no_config_app/__init__.py
/testbed/tests/apps/one_config_app/__init__.py
/testbed/tests/apps/one_config_app/apps.py
/testbed/tests/apps/tests.py
/testbed/tests/apps/two_configs_app/__init__.py
/testbed/tests/apps/two_configs_app/apps.py
/testbed/tests/apps/two_configs_one_default_app/__init__.py
/testbed/tests/apps/two_configs_one_default_app/apps.py
/testbed/tests/apps/two_default_configs_app/__init__.py
/testbed/tests/apps/two_default_configs_app/apps.py
/testbed/tests/asgi/__init__.py
/testbed/tests/asgi/tests.py
/testbed/tests/asgi/urls.py
/testbed/tests/async/__init__.py
/testbed/tests/async/models.py
/testbed/tests/async/tests.py
/testbed/tests/auth_tests/__init__.py
/testbed/tests/auth_tests/backend_alias.py
/testbed/tests/auth_tests/client.py
/testbed/tests/auth_tests/models/__init__.py
/testbed/tests/auth_tests/models/custom_permissions.py
/testbed/tests/auth_tests/models/custom_user.py
/testbed/tests/auth_tests/models/invalid_models.py
/testbed/tests/auth_tests/models/is_active.py
/testbed/tests/auth_tests/models/minimal.py
/testbed/tests/auth_tests/models/no_password.py
/testbed/tests/auth_tests/models/proxy.py
/testbed/tests/auth_tests/models/uuid_pk.py
/testbed/tests/auth_tests/models/with_custom_email_field.py
/testbed/tests/auth_tests/models/with_foreign_key.py
/testbed/tests/auth_tests/models/with_integer_username.py
/testbed/tests/auth_tests/models/with_last_login_attr.py
/testbed/tests/auth_tests/models/with_many_to_many.py
/testbed/tests/auth_tests/settings.py
/testbed/tests/auth_tests/test_admin_multidb.py
/testbed/tests/auth_tests/test_auth_backends.py
/testbed/tests/auth_tests/test_basic.py
/testbed/tests/auth_tests/test_checks.py
/testbed/tests/auth_tests/test_context_processors.py
/testbed/tests/auth_tests/test_decorators.py
/testbed/tests/auth_tests/test_forms.py
/testbed/tests/auth_tests/test_handlers.py
/testbed/tests/auth_tests/test_hashers.py
/testbed/tests/auth_tests/test_management.py
/testbed/tests/auth_tests/test_middleware.py
/testbed/tests/auth_tests/test_migrations.py
/testbed/tests/auth_tests/test_mixins.py
/testbed/tests/auth_tests/test_models.py
/testbed/tests/auth_tests/test_remote_user.py
/testbed/tests/auth_tests/test_signals.py
/testbed/tests/auth_tests/test_templates.py
/testbed/tests/auth_tests/test_tokens.py
/testbed/tests/auth_tests/test_validators.py
/testbed/tests/auth_tests/test_views.py
/testbed/tests/auth_tests/urls.py
/testbed/tests/auth_tests/urls_admin.py
/testbed/tests/auth_tests/urls_custom_user_admin.py
/testbed/tests/backends/__init__.py
/testbed/tests/backends/base/__init__.py
/testbed/tests/backends/base/app_unmigrated/__init__.py
/testbed/tests/backends/base/app_unmigrated/migrations/0001_initial.py
/testbed/tests/backends/base/app_unmigrated/migrations/__init__.py
/testbed/tests/backends/base/app_unmigrated/models.py
/testbed/tests/backends/base/test_base.py
/testbed/tests/backends/base/test_client.py
/testbed/tests/backends/base/test_creation.py
/testbed/tests/backends/base/test_features.py
/testbed/tests/backends/base/test_introspection.py
/testbed/tests/backends/base/test_operations.py
/testbed/tests/backends/base/test_schema.py
/testbed/tests/backends/models.py
/testbed/tests/backends/mysql/__init__.py
/testbed/tests/backends/mysql/test_creation.py
/testbed/tests/backends/mysql/test_features.py
/testbed/tests/backends/mysql/test_introspection.py
/testbed/tests/backends/mysql/test_operations.py
/testbed/tests/backends/mysql/test_schema.py
/testbed/tests/backends/mysql/tests.py
/testbed/tests/backends/oracle/__init__.py
/testbed/tests/backends/oracle/test_creation.py
/testbed/tests/backends/oracle/test_introspection.py
/testbed/tests/backends/oracle/test_operations.py
/testbed/tests/backends/oracle/tests.py
/testbed/tests/backends/postgresql/__init__.py
/testbed/tests/backends/postgresql/test_creation.py
/testbed/tests/backends/postgresql/test_introspection.py
/testbed/tests/backends/postgresql/test_operations.py
/testbed/tests/backends/postgresql/test_server_side_cursors.py
/testbed/tests/backends/postgresql/tests.py
/testbed/tests/backends/sqlite/__init__.py
/testbed/tests/backends/sqlite/test_creation.py
/testbed/tests/backends/sqlite/test_features.py
/testbed/tests/backends/sqlite/test_introspection.py
/testbed/tests/backends/sqlite/test_operations.py
/testbed/tests/backends/sqlite/tests.py
/testbed/tests/backends/test_ddl_references.py
/testbed/tests/backends/test_utils.py
/testbed/tests/backends/tests.py
/testbed/tests/base/__init__.py
/testbed/tests/base/models.py
/testbed/tests/bash_completion/__init__.py
/testbed/tests/bash_completion/management/__init__.py
/testbed/tests/bash_completion/management/commands/__init__.py
/testbed/tests/bash_completion/management/commands/test_command.py
/testbed/tests/bash_completion/tests.py
/testbed/tests/basic/__init__.py
/testbed/tests/basic/models.py
/testbed/tests/basic/tests.py
/testbed/tests/builtin_server/__init__.py
/testbed/tests/builtin_server/tests.py
/testbed/tests/builtin_server/urls.py
/testbed/tests/builtin_server/views.py
/testbed/tests/bulk_create/__init__.py
/testbed/tests/bulk_create/models.py
/testbed/tests/bulk_create/tests.py
/testbed/tests/cache/__init__.py
/testbed/tests/cache/closeable_cache.py
/testbed/tests/cache/liberal_backend.py
/testbed/tests/cache/models.py
/testbed/tests/cache/tests.py
/testbed/tests/check_framework/__init__.py
/testbed/tests/check_framework/apps.py
/testbed/tests/check_framework/models.py
/testbed/tests/check_framework/test_4_0_compatibility.py
/testbed/tests/check_framework/test_async_checks.py
/testbed/tests/check_framework/test_caches.py
/testbed/tests/check_framework/test_database.py
/testbed/tests/check_framework/test_files.py
/testbed/tests/check_framework/test_model_checks.py
/testbed/tests/check_framework/test_model_field_deprecation.py
/testbed/tests/check_framework/test_multi_db.py
/testbed/tests/check_framework/test_security.py
/testbed/tests/check_framework/test_templates.py
/testbed/tests/check_framework/test_translation.py
/testbed/tests/check_framework/test_urls.py
/testbed/tests/check_framework/tests.py
/testbed/tests/check_framework/urls/__init__.py
/testbed/tests/check_framework/urls/bad_class_based_error_handlers.py
/testbed/tests/check_framework/urls/bad_error_handlers_invalid_path.py
/testbed/tests/check_framework/urls/bad_function_based_error_handlers.py
/testbed/tests/check_framework/urls/beginning_with_slash.py
/testbed/tests/check_framework/urls/contains_tuple.py
/testbed/tests/check_framework/urls/good_class_based_error_handlers.py
/testbed/tests/check_framework/urls/good_function_based_error_handlers.py
/testbed/tests/check_framework/urls/include_contains_tuple.py
/testbed/tests/check_framework/urls/include_with_dollar.py
/testbed/tests/check_framework/urls/name_with_colon.py
/testbed/tests/check_framework/urls/no_warnings.py
/testbed/tests/check_framework/urls/no_warnings_i18n.py
/testbed/tests/check_framework/urls/non_unique_namespaces.py
/testbed/tests/check_framework/urls/path_compatibility/__init__.py
/testbed/tests/check_framework/urls/path_compatibility/beginning_with_caret.py
/testbed/tests/check_framework/urls/path_compatibility/contains_re_named_group.py
/testbed/tests/check_framework/urls/path_compatibility/ending_with_dollar.py
/testbed/tests/check_framework/urls/unique_namespaces.py
/testbed/tests/check_framework/urls/warning_in_include.py
/testbed/tests/conditional_processing/__init__.py
/testbed/tests/conditional_processing/tests.py
/testbed/tests/conditional_processing/urls.py
/testbed/tests/conditional_processing/views.py
/testbed/tests/constraints/__init__.py
/testbed/tests/constraints/models.py
/testbed/tests/constraints/tests.py
/testbed/tests/contenttypes_tests/__init__.py
/testbed/tests/contenttypes_tests/models.py
/testbed/tests/contenttypes_tests/operations_migrations/0001_initial.py
/testbed/tests/contenttypes_tests/operations_migrations/0002_rename_foo.py
/testbed/tests/contenttypes_tests/operations_migrations/__init__.py
/testbed/tests/contenttypes_tests/test_checks.py
/testbed/tests/contenttypes_tests/test_fields.py
/testbed/tests/contenttypes_tests/test_management.py
/testbed/tests/contenttypes_tests/test_models.py
/testbed/tests/contenttypes_tests/test_operations.py
/testbed/tests/contenttypes_tests/test_order_with_respect_to.py
/testbed/tests/contenttypes_tests/test_views.py
/testbed/tests/contenttypes_tests/urls.py
/testbed/tests/context_processors/__init__.py
/testbed/tests/context_processors/models.py
/testbed/tests/context_processors/tests.py
/testbed/tests/context_processors/urls.py
/testbed/tests/context_processors/views.py
/testbed/tests/csrf_tests/__init__.py
/testbed/tests/csrf_tests/csrf_token_error_handler_urls.py
/testbed/tests/csrf_tests/test_context_processor.py
/testbed/tests/csrf_tests/tests.py
/testbed/tests/csrf_tests/views.py
/testbed/tests/custom_columns/__init__.py
/testbed/tests/custom_columns/models.py
/testbed/tests/custom_columns/tests.py
/testbed/tests/custom_lookups/__init__.py
/testbed/tests/custom_lookups/models.py
/testbed/tests/custom_lookups/tests.py
/testbed/tests/custom_managers/__init__.py
/testbed/tests/custom_managers/models.py
/testbed/tests/custom_managers/tests.py
/testbed/tests/custom_methods/__init__.py
/testbed/tests/custom_methods/models.py
/testbed/tests/custom_methods/tests.py
/testbed/tests/custom_migration_operations/__init__.py
/testbed/tests/custom_migration_operations/more_operations.py
/testbed/tests/custom_migration_operations/operations.py
/testbed/tests/custom_pk/__init__.py
/testbed/tests/custom_pk/fields.py
/testbed/tests/custom_pk/models.py
/testbed/tests/custom_pk/tests.py
/testbed/tests/datatypes/__init__.py
/testbed/tests/datatypes/models.py
/testbed/tests/datatypes/tests.py
/testbed/tests/dates/__init__.py
/testbed/tests/dates/models.py
/testbed/tests/dates/tests.py
/testbed/tests/datetimes/__init__.py
/testbed/tests/datetimes/models.py
/testbed/tests/datetimes/tests.py
/testbed/tests/db_functions/__init__.py
/testbed/tests/db_functions/comparison/__init__.py
/testbed/tests/db_functions/comparison/test_cast.py
/testbed/tests/db_functions/comparison/test_coalesce.py
/testbed/tests/db_functions/comparison/test_collate.py
/testbed/tests/db_functions/comparison/test_greatest.py
/testbed/tests/db_functions/comparison/test_json_object.py
/testbed/tests/db_functions/comparison/test_least.py
/testbed/tests/db_functions/comparison/test_nullif.py
/testbed/tests/db_functions/datetime/__init__.py
/testbed/tests/db_functions/datetime/test_extract_trunc.py
/testbed/tests/db_functions/datetime/test_now.py
/testbed/tests/db_functions/math/__init__.py
/testbed/tests/db_functions/math/test_abs.py
/testbed/tests/db_functions/math/test_acos.py
/testbed/tests/db_functions/math/test_asin.py
/testbed/tests/db_functions/math/test_atan.py
/testbed/tests/db_functions/math/test_atan2.py
/testbed/tests/db_functions/math/test_ceil.py
/testbed/tests/db_functions/math/test_cos.py
/testbed/tests/db_functions/math/test_cot.py
/testbed/tests/db_functions/math/test_degrees.py
/testbed/tests/db_functions/math/test_exp.py
/testbed/tests/db_functions/math/test_floor.py
/testbed/tests/db_functions/math/test_ln.py
/testbed/tests/db_functions/math/test_log.py
/testbed/tests/db_functions/math/test_mod.py
/testbed/tests/db_functions/math/test_pi.py
/testbed/tests/db_functions/math/test_power.py
/testbed/tests/db_functions/math/test_radians.py
/testbed/tests/db_functions/math/test_random.py
/testbed/tests/db_functions/math/test_round.py
/testbed/tests/db_functions/math/test_sign.py
/testbed/tests/db_functions/math/test_sin.py
/testbed/tests/db_functions/math/test_sqrt.py
/testbed/tests/db_functions/math/test_tan.py
/testbed/tests/db_functions/migrations/0001_setup_extensions.py
/testbed/tests/db_functions/migrations/0002_create_test_models.py
/testbed/tests/db_functions/migrations/__init__.py
/testbed/tests/db_functions/models.py
/testbed/tests/db_functions/tests.py
/testbed/tests/db_functions/text/__init__.py
/testbed/tests/db_functions/text/test_chr.py
/testbed/tests/db_functions/text/test_concat.py
/testbed/tests/db_functions/text/test_left.py
/testbed/tests/db_functions/text/test_length.py
/testbed/tests/db_functions/text/test_lower.py
/testbed/tests/db_functions/text/test_md5.py
/testbed/tests/db_functions/text/test_ord.py
/testbed/tests/db_functions/text/test_pad.py
/testbed/tests/db_functions/text/test_repeat.py
/testbed/tests/db_functions/text/test_replace.py
/testbed/tests/db_functions/text/test_reverse.py
/testbed/tests/db_functions/text/test_right.py
/testbed/tests/db_functions/text/test_sha1.py
/testbed/tests/db_functions/text/test_sha224.py
/testbed/tests/db_functions/text/test_sha256.py
/testbed/tests/db_functions/text/test_sha384.py
/testbed/tests/db_functions/text/test_sha512.py
/testbed/tests/db_functions/text/test_strindex.py
/testbed/tests/db_functions/text/test_substr.py
/testbed/tests/db_functions/text/test_trim.py
/testbed/tests/db_functions/text/test_upper.py
/testbed/tests/db_functions/window/__init__.py
/testbed/tests/db_functions/window/test_validation.py
/testbed/tests/db_typecasts/__init__.py
/testbed/tests/db_typecasts/tests.py
/testbed/tests/db_utils/__init__.py
/testbed/tests/db_utils/tests.py
/testbed/tests/dbshell/__init__.py
/testbed/tests/dbshell/fake_client.py
/testbed/tests/dbshell/test_mysql.py
/testbed/tests/dbshell/test_oracle.py
/testbed/tests/dbshell/test_postgresql.py
/testbed/tests/dbshell/test_sqlite.py
/testbed/tests/dbshell/tests.py
/testbed/tests/decorators/__init__.py
/testbed/tests/decorators/tests.py
/testbed/tests/defer/__init__.py
/testbed/tests/defer/models.py
/testbed/tests/defer/tests.py
/testbed/tests/defer_regress/__init__.py
/testbed/tests/defer_regress/models.py
/testbed/tests/defer_regress/tests.py
/testbed/tests/delete/__init__.py
/testbed/tests/delete/models.py
/testbed/tests/delete/tests.py
/testbed/tests/delete_regress/__init__.py
/testbed/tests/delete_regress/models.py
/testbed/tests/delete_regress/tests.py
/testbed/tests/deprecation/__init__.py
/testbed/tests/deprecation/test_middleware_mixin.py
/testbed/tests/deprecation/tests.py
/testbed/tests/dispatch/__init__.py
/testbed/tests/dispatch/tests.py
/testbed/tests/distinct_on_fields/__init__.py
/testbed/tests/distinct_on_fields/models.py
/testbed/tests/distinct_on_fields/tests.py
/testbed/tests/empty/__init__.py
/testbed/tests/empty/models.py
/testbed/tests/empty/no_models/__init__.py
/testbed/tests/empty/tests.py
/testbed/tests/empty_models/__init__.py
/testbed/tests/empty_models/models.py
/testbed/tests/empty_models/test_commands.py
/testbed/tests/expressions/__init__.py
/testbed/tests/expressions/models.py
/testbed/tests/expressions/test_queryset_values.py
/testbed/tests/expressions/tests.py
/testbed/tests/expressions_case/__init__.py
/testbed/tests/expressions_case/models.py
/testbed/tests/expressions_case/tests.py
/testbed/tests/expressions_window/__init__.py
/testbed/tests/expressions_window/models.py
/testbed/tests/expressions_window/tests.py
/testbed/tests/extra_regress/__init__.py
/testbed/tests/extra_regress/models.py
/testbed/tests/extra_regress/tests.py
/testbed/tests/field_deconstruction/__init__.py
/testbed/tests/field_deconstruction/tests.py
/testbed/tests/field_defaults/__init__.py
/testbed/tests/field_defaults/models.py
/testbed/tests/field_defaults/tests.py
/testbed/tests/field_subclassing/__init__.py
/testbed/tests/field_subclassing/fields.py
/testbed/tests/field_subclassing/tests.py
/testbed/tests/file_storage/__init__.py
/testbed/tests/file_storage/models.py
/testbed/tests/file_storage/test_generate_filename.py
/testbed/tests/file_storage/tests.py
/testbed/tests/file_storage/urls.py
/testbed/tests/file_uploads/__init__.py
/testbed/tests/file_uploads/models.py
/testbed/tests/file_uploads/tests.py
/testbed/tests/file_uploads/uploadhandler.py
/testbed/tests/file_uploads/urls.py
/testbed/tests/file_uploads/views.py
/testbed/tests/files/__init__.py
/testbed/tests/files/tests.py
/testbed/tests/filtered_relation/__init__.py
/testbed/tests/filtered_relation/models.py
/testbed/tests/filtered_relation/tests.py
/testbed/tests/fixtures/__init__.py
/testbed/tests/fixtures/models.py
/testbed/tests/fixtures/tests.py
/testbed/tests/fixtures_model_package/__init__.py
/testbed/tests/fixtures_model_package/models/__init__.py
/testbed/tests/fixtures_model_package/tests.py
/testbed/tests/fixtures_regress/__init__.py
/testbed/tests/fixtures_regress/models.py
/testbed/tests/fixtures_regress/tests.py
/testbed/tests/flatpages_tests/__init__.py
/testbed/tests/flatpages_tests/absolute_urls.py
/testbed/tests/flatpages_tests/no_slash_urls.py
/testbed/tests/flatpages_tests/settings.py
/testbed/tests/flatpages_tests/test_csrf.py
/testbed/tests/flatpages_tests/test_forms.py
/testbed/tests/flatpages_tests/test_middleware.py
/testbed/tests/flatpages_tests/test_models.py
/testbed/tests/flatpages_tests/test_sitemaps.py
/testbed/tests/flatpages_tests/test_templatetags.py
/testbed/tests/flatpages_tests/test_views.py
/testbed/tests/flatpages_tests/urls.py
/testbed/tests/force_insert_update/__init__.py
/testbed/tests/force_insert_update/models.py
/testbed/tests/force_insert_update/tests.py
/testbed/tests/foreign_object/__init__.py
/testbed/tests/foreign_object/models/__init__.py
/testbed/tests/foreign_object/models/article.py
/testbed/tests/foreign_object/models/customers.py
/testbed/tests/foreign_object/models/empty_join.py
/testbed/tests/foreign_object/models/person.py
/testbed/tests/foreign_object/test_agnostic_order_trimjoin.py
/testbed/tests/foreign_object/test_empty_join.py
/testbed/tests/foreign_object/test_forms.py
/testbed/tests/foreign_object/tests.py
/testbed/tests/forms_tests/__init__.py
/testbed/tests/forms_tests/field_tests/__init__.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/__init__.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/a.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/ab.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/b.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/c/__init__.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/c/d.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/c/e.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/c/f/__init__.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/c/f/g.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/h/__init__.py
/testbed/tests/forms_tests/field_tests/filepathfield_test_dir/j/__init__.py
/testbed/tests/forms_tests/field_tests/test_base.py
/testbed/tests/forms_tests/field_tests/test_booleanfield.py
/testbed/tests/forms_tests/field_tests/test_charfield.py
/testbed/tests/forms_tests/field_tests/test_choicefield.py
/testbed/tests/forms_tests/field_tests/test_combofield.py
/testbed/tests/forms_tests/field_tests/test_datefield.py
/testbed/tests/forms_tests/field_tests/test_datetimefield.py
/testbed/tests/forms_tests/field_tests/test_decimalfield.py
/testbed/tests/forms_tests/field_tests/test_durationfield.py
/testbed/tests/forms_tests/field_tests/test_emailfield.py
/testbed/tests/forms_tests/field_tests/test_filefield.py
/testbed/tests/forms_tests/field_tests/test_filepathfield.py
/testbed/tests/forms_tests/field_tests/test_floatfield.py
/testbed/tests/forms_tests/field_tests/test_genericipaddressfield.py
/testbed/tests/forms_tests/field_tests/test_imagefield.py
/testbed/tests/forms_tests/field_tests/test_integerfield.py
/testbed/tests/forms_tests/field_tests/test_jsonfield.py
/testbed/tests/forms_tests/field_tests/test_multiplechoicefield.py
/testbed/tests/forms_tests/field_tests/test_multivaluefield.py
/testbed/tests/forms_tests/field_tests/test_nullbooleanfield.py
/testbed/tests/forms_tests/field_tests/test_regexfield.py
/testbed/tests/forms_tests/field_tests/test_slugfield.py
/testbed/tests/forms_tests/field_tests/test_splitdatetimefield.py
/testbed/tests/forms_tests/field_tests/test_timefield.py
/testbed/tests/forms_tests/field_tests/test_typedchoicefield.py
/testbed/tests/forms_tests/field_tests/test_typedmultiplechoicefield.py
/testbed/tests/forms_tests/field_tests/test_urlfield.py
/testbed/tests/forms_tests/field_tests/test_uuidfield.py
/testbed/tests/forms_tests/models.py
/testbed/tests/forms_tests/tests/__init__.py
/testbed/tests/forms_tests/tests/test_error_messages.py
/testbed/tests/forms_tests/tests/test_forms.py
/testbed/tests/forms_tests/tests/test_formsets.py
/testbed/tests/forms_tests/tests/test_i18n.py
/testbed/tests/forms_tests/tests/test_input_formats.py
/testbed/tests/forms_tests/tests/test_media.py
/testbed/tests/forms_tests/tests/test_renderers.py
/testbed/tests/forms_tests/tests/test_utils.py
/testbed/tests/forms_tests/tests/test_validators.py
/testbed/tests/forms_tests/tests/test_widgets.py
/testbed/tests/forms_tests/tests/tests.py
/testbed/tests/forms_tests/urls.py
/testbed/tests/forms_tests/views.py
/testbed/tests/forms_tests/widget_tests/__init__.py
/testbed/tests/forms_tests/widget_tests/base.py
/testbed/tests/forms_tests/widget_tests/test_checkboxinput.py
/testbed/tests/forms_tests/widget_tests/test_checkboxselectmultiple.py
/testbed/tests/forms_tests/widget_tests/test_clearablefileinput.py
/testbed/tests/forms_tests/widget_tests/test_dateinput.py
/testbed/tests/forms_tests/widget_tests/test_datetimeinput.py
/testbed/tests/forms_tests/widget_tests/test_fileinput.py
/testbed/tests/forms_tests/widget_tests/test_hiddeninput.py
/testbed/tests/forms_tests/widget_tests/test_input.py
/testbed/tests/forms_tests/widget_tests/test_multiplehiddeninput.py
/testbed/tests/forms_tests/widget_tests/test_multiwidget.py
/testbed/tests/forms_tests/widget_tests/test_nullbooleanselect.py
/testbed/tests/forms_tests/widget_tests/test_numberinput.py
/testbed/tests/forms_tests/widget_tests/test_passwordinput.py
/testbed/tests/forms_tests/widget_tests/test_radioselect.py
/testbed/tests/forms_tests/widget_tests/test_select.py
/testbed/tests/forms_tests/widget_tests/test_selectdatewidget.py
/testbed/tests/forms_tests/widget_tests/test_selectmultiple.py
/testbed/tests/forms_tests/widget_tests/test_splitdatetimewidget.py
/testbed/tests/forms_tests/widget_tests/test_splithiddendatetimewidget.py
/testbed/tests/forms_tests/widget_tests/test_textarea.py
/testbed/tests/forms_tests/widget_tests/test_textinput.py
/testbed/tests/forms_tests/widget_tests/test_timeinput.py
/testbed/tests/forms_tests/widget_tests/test_widget.py
/testbed/tests/from_db_value/__init__.py
/testbed/tests/from_db_value/models.py
/testbed/tests/from_db_value/tests.py
/testbed/tests/generic_inline_admin/__init__.py
/testbed/tests/generic_inline_admin/admin.py
/testbed/tests/generic_inline_admin/models.py
/testbed/tests/generic_inline_admin/tests.py
/testbed/tests/generic_inline_admin/urls.py
/testbed/tests/generic_relations/__init__.py
/testbed/tests/generic_relations/models.py
/testbed/tests/generic_relations/test_forms.py
/testbed/tests/generic_relations/tests.py
/testbed/tests/generic_relations_regress/__init__.py
/testbed/tests/generic_relations_regress/models.py
/testbed/tests/generic_relations_regress/tests.py
/testbed/tests/generic_views/__init__.py
/testbed/tests/generic_views/forms.py
/testbed/tests/generic_views/models.py
/testbed/tests/generic_views/test_base.py
/testbed/tests/generic_views/test_dates.py
/testbed/tests/generic_views/test_detail.py
/testbed/tests/generic_views/test_edit.py
/testbed/tests/generic_views/test_list.py
/testbed/tests/generic_views/urls.py
/testbed/tests/generic_views/views.py
/testbed/tests/get_earliest_or_latest/__init__.py
/testbed/tests/get_earliest_or_latest/models.py
/testbed/tests/get_earliest_or_latest/tests.py
/testbed/tests/get_object_or_404/__init__.py
/testbed/tests/get_object_or_404/models.py
/testbed/tests/get_object_or_404/tests.py
/testbed/tests/get_or_create/__init__.py
/testbed/tests/get_or_create/models.py
/testbed/tests/get_or_create/tests.py
/testbed/tests/gis_tests/__init__.py
/testbed/tests/gis_tests/admin.py
/testbed/tests/gis_tests/data/__init__.py
/testbed/tests/gis_tests/data/rasters/__init__.py
/testbed/tests/gis_tests/data/rasters/textrasters.py
/testbed/tests/gis_tests/distapp/__init__.py
/testbed/tests/gis_tests/distapp/models.py
/testbed/tests/gis_tests/distapp/tests.py
/testbed/tests/gis_tests/gdal_tests/__init__.py
/testbed/tests/gis_tests/gdal_tests/test_driver.py
/testbed/tests/gis_tests/gdal_tests/test_ds.py
/testbed/tests/gis_tests/gdal_tests/test_envelope.py
/testbed/tests/gis_tests/gdal_tests/test_geom.py
/testbed/tests/gis_tests/gdal_tests/test_raster.py
/testbed/tests/gis_tests/gdal_tests/test_srs.py
/testbed/tests/gis_tests/gdal_tests/tests.py
/testbed/tests/gis_tests/geo3d/__init__.py
/testbed/tests/gis_tests/geo3d/models.py
/testbed/tests/gis_tests/geo3d/tests.py
/testbed/tests/gis_tests/geo3d/views.py
/testbed/tests/gis_tests/geoadmin/__init__.py
/testbed/tests/gis_tests/geoadmin/admin.py
/testbed/tests/gis_tests/geoadmin/models.py
/testbed/tests/gis_tests/geoadmin/tests.py
/testbed/tests/gis_tests/geoadmin/urls.py
/testbed/tests/gis_tests/geoapp/__init__.py
/testbed/tests/gis_tests/geoapp/feeds.py
/testbed/tests/gis_tests/geoapp/models.py
/testbed/tests/gis_tests/geoapp/sitemaps.py
/testbed/tests/gis_tests/geoapp/test_expressions.py
/testbed/tests/gis_tests/geoapp/test_feeds.py
/testbed/tests/gis_tests/geoapp/test_functions.py
/testbed/tests/gis_tests/geoapp/test_indexes.py
/testbed/tests/gis_tests/geoapp/test_regress.py
/testbed/tests/gis_tests/geoapp/test_serializers.py
/testbed/tests/gis_tests/geoapp/test_sitemaps.py
/testbed/tests/gis_tests/geoapp/tests.py
/testbed/tests/gis_tests/geoapp/urls.py
/testbed/tests/gis_tests/geogapp/__init__.py
/testbed/tests/gis_tests/geogapp/models.py
/testbed/tests/gis_tests/geogapp/tests.py
/testbed/tests/gis_tests/geos_tests/__init__.py
/testbed/tests/gis_tests/geos_tests/test_coordseq.py
/testbed/tests/gis_tests/geos_tests/test_geos.py
/testbed/tests/gis_tests/geos_tests/test_geos_mutation.py
/testbed/tests/gis_tests/geos_tests/test_io.py
/testbed/tests/gis_tests/geos_tests/test_mutable_list.py
/testbed/tests/gis_tests/gis_migrations/__init__.py
/testbed/tests/gis_tests/gis_migrations/migrations/0001_setup_extensions.py
/testbed/tests/gis_tests/gis_migrations/migrations/0002_create_models.py
/testbed/tests/gis_tests/gis_migrations/migrations/__init__.py
/testbed/tests/gis_tests/gis_migrations/test_commands.py
/testbed/tests/gis_tests/gis_migrations/test_operations.py
/testbed/tests/gis_tests/inspectapp/__init__.py
/testbed/tests/gis_tests/inspectapp/models.py
/testbed/tests/gis_tests/inspectapp/tests.py
/testbed/tests/gis_tests/layermap/__init__.py
/testbed/tests/gis_tests/layermap/models.py
/testbed/tests/gis_tests/layermap/tests.py
/testbed/tests/gis_tests/models.py
/testbed/tests/gis_tests/rasterapp/__init__.py
/testbed/tests/gis_tests/rasterapp/migrations/0001_setup_extensions.py
/testbed/tests/gis_tests/rasterapp/migrations/0002_rastermodels.py
/testbed/tests/gis_tests/rasterapp/migrations/__init__.py
/testbed/tests/gis_tests/rasterapp/models.py
/testbed/tests/gis_tests/rasterapp/test_rasterfield.py
/testbed/tests/gis_tests/relatedapp/__init__.py
/testbed/tests/gis_tests/relatedapp/models.py
/testbed/tests/gis_tests/relatedapp/tests.py
/testbed/tests/gis_tests/test_data.py
/testbed/tests/gis_tests/test_fields.py
/testbed/tests/gis_tests/test_geoforms.py
/testbed/tests/gis_tests/test_geoip2.py
/testbed/tests/gis_tests/test_gis_tests_utils.py
/testbed/tests/gis_tests/test_measure.py
/testbed/tests/gis_tests/test_ptr.py
/testbed/tests/gis_tests/test_spatialrefsys.py
/testbed/tests/gis_tests/tests.py
/testbed/tests/gis_tests/utils.py
/testbed/tests/handlers/__init__.py
/testbed/tests/handlers/test_exception.py
/testbed/tests/handlers/tests.py
/testbed/tests/handlers/tests_custom_error_handlers.py
/testbed/tests/handlers/urls.py
/testbed/tests/handlers/views.py
/testbed/tests/httpwrappers/__init__.py
/testbed/tests/httpwrappers/tests.py
/testbed/tests/humanize_tests/__init__.py
/testbed/tests/humanize_tests/tests.py
/testbed/tests/i18n/__init__.py
/testbed/tests/i18n/commands/__init__.py
/testbed/tests/i18n/contenttypes/__init__.py
/testbed/tests/i18n/contenttypes/tests.py
/testbed/tests/i18n/exclude/__init__.py
/testbed/tests/i18n/forms.py
/testbed/tests/i18n/loading_app/__init__.py
/testbed/tests/i18n/loading_app/apps.py
/testbed/tests/i18n/models.py
/testbed/tests/i18n/other/__init__.py
/testbed/tests/i18n/other/locale/__init__.py
/testbed/tests/i18n/other/locale/de/__init__.py
/testbed/tests/i18n/other/locale/de/formats.py
/testbed/tests/i18n/other/locale/fr/__init__.py
/testbed/tests/i18n/other/locale/fr/formats.py
/testbed/tests/i18n/other2/__init__.py
/testbed/tests/i18n/other2/locale/__init__.py
/testbed/tests/i18n/other2/locale/de/__init__.py
/testbed/tests/i18n/other2/locale/de/formats.py
/testbed/tests/i18n/patterns/__init__.py
/testbed/tests/i18n/patterns/tests.py
/testbed/tests/i18n/patterns/urls/__init__.py
/testbed/tests/i18n/patterns/urls/default.py
/testbed/tests/i18n/patterns/urls/disabled.py
/testbed/tests/i18n/patterns/urls/included.py
/testbed/tests/i18n/patterns/urls/namespace.py
/testbed/tests/i18n/patterns/urls/path_unused.py
/testbed/tests/i18n/patterns/urls/wrong.py
/testbed/tests/i18n/patterns/urls/wrong_namespace.py
/testbed/tests/i18n/project_dir/__init__.py
/testbed/tests/i18n/project_dir/app_no_locale/__init__.py
/testbed/tests/i18n/project_dir/app_no_locale/models.py
/testbed/tests/i18n/project_dir/app_with_locale/__init__.py
/testbed/tests/i18n/project_dir/app_with_locale/models.py
/testbed/tests/i18n/resolution/__init__.py
/testbed/tests/i18n/sampleproject/manage.py
/testbed/tests/i18n/sampleproject/sampleproject/__init__.py
/testbed/tests/i18n/sampleproject/sampleproject/settings.py
/testbed/tests/i18n/sampleproject/update_catalogs.py
/testbed/tests/i18n/territorial_fallback/__init__.py
/testbed/tests/i18n/test_compilation.py
/testbed/tests/i18n/test_extraction.py
/testbed/tests/i18n/test_management.py
/testbed/tests/i18n/test_percents.py
/testbed/tests/i18n/tests.py
/testbed/tests/i18n/urls.py
/testbed/tests/i18n/urls_default_unprefixed.py
/testbed/tests/i18n/utils.py
/testbed/tests/import_error_package/__init__.py
/testbed/tests/indexes/__init__.py
/testbed/tests/indexes/models.py
/testbed/tests/indexes/tests.py
/testbed/tests/inline_formsets/__init__.py
/testbed/tests/inline_formsets/models.py
/testbed/tests/inline_formsets/tests.py
/testbed/tests/inspectdb/__init__.py
/testbed/tests/inspectdb/models.py
/testbed/tests/inspectdb/tests.py
/testbed/tests/introspection/__init__.py
/testbed/tests/introspection/models.py
/testbed/tests/introspection/tests.py
/testbed/tests/invalid_models_tests/__init__.py
/testbed/tests/invalid_models_tests/test_backend_specific.py
/testbed/tests/invalid_models_tests/test_custom_fields.py
/testbed/tests/invalid_models_tests/test_deprecated_fields.py
/testbed/tests/invalid_models_tests/test_models.py
/testbed/tests/invalid_models_tests/test_ordinary_fields.py
/testbed/tests/invalid_models_tests/test_relative_fields.py
/testbed/tests/known_related_objects/__init__.py
/testbed/tests/known_related_objects/models.py
/testbed/tests/known_related_objects/tests.py
/testbed/tests/logging_tests/__init__.py
/testbed/tests/logging_tests/logconfig.py
/testbed/tests/logging_tests/tests.py
/testbed/tests/logging_tests/urls.py
/testbed/tests/logging_tests/urls_i18n.py
/testbed/tests/logging_tests/views.py
/testbed/tests/lookup/__init__.py
/testbed/tests/lookup/models.py
/testbed/tests/lookup/test_decimalfield.py
/testbed/tests/lookup/test_lookups.py
/testbed/tests/lookup/test_timefield.py
/testbed/tests/lookup/tests.py
/testbed/tests/m2m_and_m2o/__init__.py
/testbed/tests/m2m_and_m2o/models.py
/testbed/tests/m2m_and_m2o/tests.py
/testbed/tests/m2m_intermediary/__init__.py
/testbed/tests/m2m_intermediary/models.py
/testbed/tests/m2m_intermediary/tests.py
/testbed/tests/m2m_multiple/__init__.py
/testbed/tests/m2m_multiple/models.py
/testbed/tests/m2m_multiple/tests.py
/testbed/tests/m2m_recursive/__init__.py
/testbed/tests/m2m_recursive/models.py
/testbed/tests/m2m_recursive/tests.py
/testbed/tests/m2m_regress/__init__.py
/testbed/tests/m2m_regress/models.py
/testbed/tests/m2m_regress/tests.py
/testbed/tests/m2m_signals/__init__.py
/testbed/tests/m2m_signals/models.py
/testbed/tests/m2m_signals/tests.py
/testbed/tests/m2m_through/__init__.py
/testbed/tests/m2m_through/models.py
/testbed/tests/m2m_through/tests.py
/testbed/tests/m2m_through_regress/__init__.py
/testbed/tests/m2m_through_regress/models.py
/testbed/tests/m2m_through_regress/test_multitable.py
/testbed/tests/m2m_through_regress/tests.py
/testbed/tests/m2o_recursive/__init__.py
/testbed/tests/m2o_recursive/models.py
/testbed/tests/m2o_recursive/tests.py
/testbed/tests/mail/__init__.py
/testbed/tests/mail/custombackend.py
/testbed/tests/mail/test_sendtestemail.py
/testbed/tests/mail/tests.py
/testbed/tests/managers_regress/__init__.py
/testbed/tests/managers_regress/models.py
/testbed/tests/managers_regress/tests.py
/testbed/tests/many_to_many/__init__.py
/testbed/tests/many_to_many/models.py
/testbed/tests/many_to_many/tests.py
/testbed/tests/many_to_one/__init__.py
/testbed/tests/many_to_one/models.py
/testbed/tests/many_to_one/tests.py
/testbed/tests/many_to_one_null/__init__.py
/testbed/tests/many_to_one_null/models.py
/testbed/tests/many_to_one_null/tests.py
/testbed/tests/max_lengths/__init__.py
/testbed/tests/max_lengths/models.py
/testbed/tests/max_lengths/tests.py
/testbed/tests/messages_tests/__init__.py
/testbed/tests/messages_tests/base.py
/testbed/tests/messages_tests/test_api.py
/testbed/tests/messages_tests/test_cookie.py
/testbed/tests/messages_tests/test_fallback.py
/testbed/tests/messages_tests/test_middleware.py
/testbed/tests/messages_tests/test_mixins.py
/testbed/tests/messages_tests/test_session.py
/testbed/tests/messages_tests/tests.py
/testbed/tests/messages_tests/urls.py
/testbed/tests/middleware/__init__.py
/testbed/tests/middleware/cond_get_urls.py
/testbed/tests/middleware/extra_urls.py
/testbed/tests/middleware/test_security.py
/testbed/tests/middleware/tests.py
/testbed/tests/middleware/urls.py
/testbed/tests/middleware/views.py
/testbed/tests/middleware_exceptions/__init__.py
/testbed/tests/middleware_exceptions/middleware.py
/testbed/tests/middleware_exceptions/tests.py
/testbed/tests/middleware_exceptions/urls.py
/testbed/tests/middleware_exceptions/views.py
/testbed/tests/migrate_signals/__init__.py
/testbed/tests/migrate_signals/custom_migrations/0001_initial.py
/testbed/tests/migrate_signals/custom_migrations/__init__.py
/testbed/tests/migrate_signals/models.py
/testbed/tests/migrate_signals/tests.py
/testbed/tests/migration_test_data_persistence/__init__.py
/testbed/tests/migration_test_data_persistence/migrations/0001_initial.py
/testbed/tests/migration_test_data_persistence/migrations/0002_add_book.py
/testbed/tests/migration_test_data_persistence/migrations/__init__.py
/testbed/tests/migration_test_data_persistence/models.py
/testbed/tests/migration_test_data_persistence/tests.py
/testbed/tests/migrations/__init__.py
/testbed/tests/migrations/deprecated_field_migrations/0001_initial.py
/testbed/tests/migrations/deprecated_field_migrations/0002_remove_ipaddressfield_ip.py
/testbed/tests/migrations/deprecated_field_migrations/__init__.py
/testbed/tests/migrations/faulty_migrations/__init__.py
/testbed/tests/migrations/faulty_migrations/file.py
/testbed/tests/migrations/faulty_migrations/namespace/foo/__init__.py
/testbed/tests/migrations/migrations_test_apps/__init__.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/__init__.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/author_app/__init__.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/author_app/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/author_app/migrations/0002_alter_id.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/author_app/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/book_app/__init__.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/book_app/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/alter_fk/book_app/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/conflicting_app_with_dependencies/__init__.py
/testbed/tests/migrations/migrations_test_apps/conflicting_app_with_dependencies/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/conflicting_app_with_dependencies/migrations/0002_conflicting_second.py
/testbed/tests/migrations/migrations_test_apps/conflicting_app_with_dependencies/migrations/0002_second.py
/testbed/tests/migrations/migrations_test_apps/conflicting_app_with_dependencies/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/migrations/0002_a2.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/migrations/0003_a3.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/migrations/0004_a4.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_a/models.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/migrations/0002_b2.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/migrations/0003_b3.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_b/models.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/migrations/0002_c2.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/migrations/0003_c3.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/lookuperror_c/models.py
/testbed/tests/migrations/migrations_test_apps/migrated_app/__init__.py
/testbed/tests/migrations/migrations_test_apps/migrated_app/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/migrated_app/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/migrated_app/models.py
/testbed/tests/migrations/migrations_test_apps/migrated_unapplied_app/__init__.py
/testbed/tests/migrations/migrations_test_apps/migrated_unapplied_app/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/migrated_unapplied_app/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/migrated_unapplied_app/models.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_a/__init__.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_a/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_a/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_b/__init__.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_b/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_b/migrations/0002_add_field.py
/testbed/tests/migrations/migrations_test_apps/mutate_state_b/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/normal/__init__.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app/__init__.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app/models.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app_simple/__init__.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app_simple/models.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app_syncdb/__init__.py
/testbed/tests/migrations/migrations_test_apps/unmigrated_app_syncdb/models.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/__init__.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/migrations/0001_initial.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/migrations/0002_conflicting_second.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/migrations/0002_second.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/migrations/__init__.py
/testbed/tests/migrations/migrations_test_apps/unspecified_app_with_conflict/models.py
/testbed/tests/migrations/migrations_test_apps/with_package_model/__init__.py
/testbed/tests/migrations/migrations_test_apps/with_package_model/models/__init__.py
/testbed/tests/migrations/migrations_test_apps/without_init_file/__init__.py
/testbed/tests/migrations/models.py
/testbed/tests/migrations/related_models_app/__init__.py
/testbed/tests/migrations/routers.py
/testbed/tests/migrations/test_add_many_to_many_field_initial/0001_initial.py
/testbed/tests/migrations/test_add_many_to_many_field_initial/0002_initial.py
/testbed/tests/migrations/test_add_many_to_many_field_initial/__init__.py
/testbed/tests/migrations/test_auto_now_add/0001_initial.py
/testbed/tests/migrations/test_auto_now_add/__init__.py
/testbed/tests/migrations/test_autodetector.py
/testbed/tests/migrations/test_base.py
/testbed/tests/migrations/test_commands.py
/testbed/tests/migrations/test_deprecated_fields.py
/testbed/tests/migrations/test_exceptions.py
/testbed/tests/migrations/test_executor.py
/testbed/tests/migrations/test_fake_initial_case_insensitive/fake_initial/0001_initial.py
/testbed/tests/migrations/test_fake_initial_case_insensitive/fake_initial/__init__.py
/testbed/tests/migrations/test_fake_initial_case_insensitive/initial/0001_initial.py
/testbed/tests/migrations/test_fake_initial_case_insensitive/initial/__init__.py
/testbed/tests/migrations/test_graph.py
/testbed/tests/migrations/test_loader.py
/testbed/tests/migrations/test_migrations/0001_initial.py
/testbed/tests/migrations/test_migrations/0002_second.py
/testbed/tests/migrations/test_migrations/__init__.py
/testbed/tests/migrations/test_migrations_atomic_operation/0001_initial.py
/testbed/tests/migrations/test_migrations_atomic_operation/__init__.py
/testbed/tests/migrations/test_migrations_backwards_deps_1/0001_initial.py
/testbed/tests/migrations/test_migrations_backwards_deps_1/0002_second.py
/testbed/tests/migrations/test_migrations_bad_pyc/__init__.py
/testbed/tests/migrations/test_migrations_clashing_prefix/__init__.py
/testbed/tests/migrations/test_migrations_clashing_prefix/a.py
/testbed/tests/migrations/test_migrations_clashing_prefix/ab.py
/testbed/tests/migrations/test_migrations_conflict/0001_initial.py
/testbed/tests/migrations/test_migrations_conflict/0002_conflicting_second.py
/testbed/tests/migrations/test_migrations_conflict/0002_second.py
/testbed/tests/migrations/test_migrations_conflict/__init__.py
/testbed/tests/migrations/test_migrations_conflict_long_name/0001_initial.py
/testbed/tests/migrations/test_migrations_conflict_long_name/0002_conflicting_second_migration_with_long_name.py
/testbed/tests/migrations/test_migrations_conflict_long_name/0002_second.py
/testbed/tests/migrations/test_migrations_conflict_long_name/__init__.py
/testbed/tests/migrations/test_migrations_custom_user/0001_initial.py
/testbed/tests/migrations/test_migrations_custom_user/__init__.py
/testbed/tests/migrations/test_migrations_empty/__init__.py
/testbed/tests/migrations/test_migrations_fake_split_initial/0001_initial.py
/testbed/tests/migrations/test_migrations_fake_split_initial/0002_second.py
/testbed/tests/migrations/test_migrations_fake_split_initial/__init__.py
/testbed/tests/migrations/test_migrations_first/__init__.py
/testbed/tests/migrations/test_migrations_first/second.py
/testbed/tests/migrations/test_migrations_first/thefirst.py
/testbed/tests/migrations/test_migrations_initial_false/0001_not_initial.py
/testbed/tests/migrations/test_migrations_initial_false/__init__.py
/testbed/tests/migrations/test_migrations_namespace_package/0001_initial.py
/testbed/tests/migrations/test_migrations_no_ancestor/0001_initial.py
/testbed/tests/migrations/test_migrations_no_ancestor/0002_conflicting_second.py
/testbed/tests/migrations/test_migrations_no_ancestor/0002_second.py
/testbed/tests/migrations/test_migrations_no_ancestor/__init__.py
/testbed/tests/migrations/test_migrations_no_changes/0001_initial.py
/testbed/tests/migrations/test_migrations_no_changes/0002_second.py
/testbed/tests/migrations/test_migrations_no_changes/0003_third.py
/testbed/tests/migrations/test_migrations_no_changes/__init__.py
/testbed/tests/migrations/test_migrations_no_default/0001_initial.py
/testbed/tests/migrations/test_migrations_no_default/__init__.py
/testbed/tests/migrations/test_migrations_no_operations/0001_initial.py
/testbed/tests/migrations/test_migrations_no_operations/__init__.py
/testbed/tests/migrations/test_migrations_non_atomic/0001_initial.py
/testbed/tests/migrations/test_migrations_non_atomic/__init__.py
/testbed/tests/migrations/test_migrations_order/0001.py
/testbed/tests/migrations/test_migrations_order/__init__.py
/testbed/tests/migrations/test_migrations_plan/0001_initial.py
/testbed/tests/migrations/test_migrations_plan/0002_second.py
/testbed/tests/migrations/test_migrations_plan/0003_third.py
/testbed/tests/migrations/test_migrations_plan/0004_fourth.py
/testbed/tests/migrations/test_migrations_plan/0005_fifth.py
/testbed/tests/migrations/test_migrations_plan/__init__.py
/testbed/tests/migrations/test_migrations_private/.util.py
/testbed/tests/migrations/test_migrations_private/0001_initial.py
/testbed/tests/migrations/test_migrations_private/__init__.py
/testbed/tests/migrations/test_migrations_private/_util.py
/testbed/tests/migrations/test_migrations_private/~util.py
/testbed/tests/migrations/test_migrations_run_before/0001_initial.py
/testbed/tests/migrations/test_migrations_run_before/0002_second.py
/testbed/tests/migrations/test_migrations_run_before/0003_third.py
/testbed/tests/migrations/test_migrations_run_before/__init__.py
/testbed/tests/migrations/test_migrations_squashed/0001_initial.py
/testbed/tests/migrations/test_migrations_squashed/0001_squashed_0002.py
/testbed/tests/migrations/test_migrations_squashed/0002_second.py
/testbed/tests/migrations/test_migrations_squashed/__init__.py
/testbed/tests/migrations/test_migrations_squashed_complex/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/3_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/3_squashed_5.py
/testbed/tests/migrations/test_migrations_squashed_complex/4_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/5_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/6_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/7_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex/__init__.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/__init__.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/2_squashed_3.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/3_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/4_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app1/__init__.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app2/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app2/1_squashed_2.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app2/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_complex_multi_apps/app2/__init__.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/3_squashed_5.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/6_auto.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/7_auto.py
/testbed/tests/migrations/test_migrations_squashed_erroneous/__init__.py
/testbed/tests/migrations/test_migrations_squashed_extra/0001_initial.py
/testbed/tests/migrations/test_migrations_squashed_extra/0001_squashed_0002.py
/testbed/tests/migrations/test_migrations_squashed_extra/0002_second.py
/testbed/tests/migrations/test_migrations_squashed_extra/0003_third.py
/testbed/tests/migrations/test_migrations_squashed_extra/__init__.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/__init__.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/2_squashed_3.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/3_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/4_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app1/__init__.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app2/1_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app2/1_squashed_2.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app2/2_auto.py
/testbed/tests/migrations/test_migrations_squashed_ref_squashed/app2/__init__.py
/testbed/tests/migrations/test_migrations_unmigdep/0001_initial.py
/testbed/tests/migrations/test_migrations_unmigdep/__init__.py
/testbed/tests/migrations/test_multidb.py
/testbed/tests/migrations/test_operations.py
/testbed/tests/migrations/test_optimizer.py
/testbed/tests/migrations/test_questioner.py
/testbed/tests/migrations/test_state.py
/testbed/tests/migrations/test_writer.py
/testbed/tests/migrations2/__init__.py
/testbed/tests/migrations2/models.py
/testbed/tests/migrations2/test_migrations_2/0001_initial.py
/testbed/tests/migrations2/test_migrations_2/__init__.py
/testbed/tests/migrations2/test_migrations_2_first/0001_initial.py
/testbed/tests/migrations2/test_migrations_2_first/0002_second.py
/testbed/tests/migrations2/test_migrations_2_first/__init__.py
/testbed/tests/migrations2/test_migrations_2_no_deps/0001_initial.py
/testbed/tests/migrations2/test_migrations_2_no_deps/__init__.py
/testbed/tests/model_enums/__init__.py
/testbed/tests/model_enums/tests.py
/testbed/tests/model_fields/__init__.py
/testbed/tests/model_fields/models.py
/testbed/tests/model_fields/test_autofield.py
/testbed/tests/model_fields/test_binaryfield.py
/testbed/tests/model_fields/test_booleanfield.py
/testbed/tests/model_fields/test_charfield.py
/testbed/tests/model_fields/test_datetimefield.py
/testbed/tests/model_fields/test_decimalfield.py
/testbed/tests/model_fields/test_durationfield.py
/testbed/tests/model_fields/test_field_flags.py
/testbed/tests/model_fields/test_filefield.py
/testbed/tests/model_fields/test_filepathfield.py
/testbed/tests/model_fields/test_floatfield.py
/testbed/tests/model
```

---

## STEP 3

### RESPONSE
```
Let's search specifically for the ReadOnlyPasswordHashWidget:
```

### ACTION
```
grep -r "ReadOnlyPasswordHashWidget" /testbed
```

### OBSERVATION
```
/testbed/tests/auth_tests/test_views.py:        # ReadOnlyPasswordHashWidget is used to render the field.
/testbed/tests/auth_tests/test_forms.py:    PasswordResetForm, ReadOnlyPasswordHashField, ReadOnlyPasswordHashWidget,
/testbed/tests/auth_tests/test_forms.py:        # ReadOnlyPasswordHashWidget needs the initial
/testbed/tests/auth_tests/test_forms.py:        widget = ReadOnlyPasswordHashWidget()
/testbed/tests/auth_tests/test_forms.py:        widget = ReadOnlyPasswordHashWidget()
/testbed/docs/releases/1.11.1.txt:* Fixed layout of ``ReadOnlyPasswordHashWidget`` (used in the admin's user
/testbed/django/contrib/auth/forms.py:class ReadOnlyPasswordHashWidget(forms.Widget):
/testbed/django/contrib/auth/forms.py:    widget = ReadOnlyPasswordHashWidget
/testbed/django/contrib/admin/helpers.py:                # ReadOnlyPasswordHashWidget.
```

---

## STEP 4

### RESPONSE
```
Now let's look at the implementation of ReadOnlyPasswordHashWidget:
```

### ACTION
```
str_replace_editor view /testbed/django/contrib/auth/forms.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/contrib/auth/forms.py:
     1	import unicodedata
     2	
     3	from django import forms
     4	from django.contrib.auth import (
     5	    authenticate, get_user_model, password_validation,
     6	)
     7	from django.contrib.auth.hashers import (
     8	    UNUSABLE_PASSWORD_PREFIX, identify_hasher,
     9	)
    10	from django.contrib.auth.models import User
    11	from django.contrib.auth.tokens import default_token_generator
    12	from django.contrib.sites.shortcuts import get_current_site
    13	from django.core.exceptions import ValidationError
    14	from django.core.mail import EmailMultiAlternatives
    15	from django.template import loader
    16	from django.utils.encoding import force_bytes
    17	from django.utils.http import urlsafe_base64_encode
    18	from django.utils.text import capfirst
    19	from django.utils.translation import gettext, gettext_lazy as _
    20	
    21	UserModel = get_user_model()
    22	
    23	
    24	def _unicode_ci_compare(s1, s2):
    25	    """
    26	    Perform case-insensitive comparison of two identifiers, using the
    27	    recommended algorithm from Unicode Technical Report 36, section
    28	    2.11.2(B)(2).
    29	    """
    30	    return unicodedata.normalize('NFKC', s1).casefold() == unicodedata.normalize('NFKC', s2).casefold()
    31	
    32	
    33	class ReadOnlyPasswordHashWidget(forms.Widget):
    34	    template_name = 'auth/widgets/read_only_password_hash.html'
    35	    read_only = True
    36	
    37	    def get_context(self, name, value, attrs):
    38	        context = super().get_context(name, value, attrs)
    39	        summary = []
    40	        if not value or value.startswith(UNUSABLE_PASSWORD_PREFIX):
    41	            summary.append({'label': gettext("No password set.")})
    42	        else:
    43	            try:
    44	                hasher = identify_hasher(value)
    45	            except ValueError:
    46	                summary.append({'label': gettext("Invalid password format or unknown hashing algorithm.")})
    47	            else:
    48	                for key, value_ in hasher.safe_summary(value).items():
    49	                    summary.append({'label': gettext(key), 'value': value_})
    50	        context['summary'] = summary
    51	        return context
    52	
    53	
    54	class ReadOnlyPasswordHashField(forms.Field):
    55	    widget = ReadOnlyPasswordHashWidget
    56	
    57	    def __init__(self, *args, **kwargs):
    58	        kwargs.setdefault("required", False)
    59	        kwargs.setdefault('disabled', True)
    60	        super().__init__(*args, **kwargs)
    61	
    62	
    63	class UsernameField(forms.CharField):
    64	    def to_python(self, value):
    65	        return unicodedata.normalize('NFKC', super().to_python(value))
    66	
    67	    def widget_attrs(self, widget):
    68	        return {
    69	            **super().widget_attrs(widget),
    70	            'autocapitalize': 'none',
    71	            'autocomplete': 'username',
    72	        }
    73	
    74	
    75	class UserCreationForm(forms.ModelForm):
    76	    """
    77	    A form that creates a user, with no privileges, from the given username and
    78	    password.
    79	    """
    80	    error_messages = {
    81	        'password_mismatch': _('The two password fields didn’t match.'),
    82	    }
    83	    password1 = forms.CharField(
    84	        label=_("Password"),
    85	        strip=False,
    86	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    87	        help_text=password_validation.password_validators_help_text_html(),
    88	    )
    89	    password2 = forms.CharField(
    90	        label=_("Password confirmation"),
    91	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    92	        strip=False,
    93	        help_text=_("Enter the same password as before, for verification."),
    94	    )
    95	
    96	    class Meta:
    97	        model = User
    98	        fields = ("username",)
    99	        field_classes = {'username': UsernameField}
   100	
   101	    def __init__(self, *args, **kwargs):
   102	        super().__init__(*args, **kwargs)
   103	        if self._meta.model.USERNAME_FIELD in self.fields:
   104	            self.fields[self._meta.model.USERNAME_FIELD].widget.attrs['autofocus'] = True
   105	
   106	    def clean_password2(self):
   107	        password1 = self.cleaned_data.get("password1")
   108	        password2 = self.cleaned_data.get("password2")
   109	        if password1 and password2 and password1 != password2:
   110	            raise ValidationError(
   111	                self.error_messages['password_mismatch'],
   112	                code='password_mismatch',
   113	            )
   114	        return password2
   115	
   116	    def _post_clean(self):
   117	        super()._post_clean()
   118	        # Validate the password after self.instance is updated with form data
   119	        # by super().
   120	        password = self.cleaned_data.get('password2')
   121	        if password:
   122	            try:
   123	                password_validation.validate_password(password, self.instance)
   124	            except ValidationError as error:
   125	                self.add_error('password2', error)
   126	
   127	    def save(self, commit=True):
   128	        user = super().save(commit=False)
   129	        user.set_password(self.cleaned_data["password1"])
   130	        if commit:
   131	            user.save()
   132	        return user
   133	
   134	
   135	class UserChangeForm(forms.ModelForm):
   136	    password = ReadOnlyPasswordHashField(
   137	        label=_("Password"),
   138	        help_text=_(
   139	            'Raw passwords are not stored, so there is no way to see this '
   140	            'user’s password, but you can change the password using '
   141	            '<a href="{}">this form</a>.'
   142	        ),
   143	    )
   144	
   145	    class Meta:
   146	        model = User
   147	        fields = '__all__'
   148	        field_classes = {'username': UsernameField}
   149	
   150	    def __init__(self, *args, **kwargs):
   151	        super().__init__(*args, **kwargs)
   152	        password = self.fields.get('password')
   153	        if password:
   154	            password.help_text = password.help_text.format('../password/')
   155	        user_permissions = self.fields.get('user_permissions')
   156	        if user_permissions:
   157	            user_permissions.queryset = user_permissions.queryset.select_related('content_type')
   158	
   159	
   160	class AuthenticationForm(forms.Form):
   161	    """
   162	    Base class for authenticating users. Extend this to get a form that accepts
   163	    username/password logins.
   164	    """
   165	    username = UsernameField(widget=forms.TextInput(attrs={'autofocus': True}))
   166	    password = forms.CharField(
   167	        label=_("Password"),
   168	        strip=False,
   169	        widget=forms.PasswordInput(attrs={'autocomplete': 'current-password'}),
   170	    )
   171	
   172	    error_messages = {
   173	        'invalid_login': _(
   174	            "Please enter a correct %(username)s and password. Note that both "
   175	            "fields may be case-sensitive."
   176	        ),
   177	        'inactive': _("This account is inactive."),
   178	    }
   179	
   180	    def __init__(self, request=None, *args, **kwargs):
   181	        """
   182	        The 'request' parameter is set for custom auth use by subclasses.
   183	        The form data comes in via the standard 'data' kwarg.
   184	        """
   185	        self.request = request
   186	        self.user_cache = None
   187	        super().__init__(*args, **kwargs)
   188	
   189	        # Set the max length and label for the "username" field.
   190	        self.username_field = UserModel._meta.get_field(UserModel.USERNAME_FIELD)
   191	        username_max_length = self.username_field.max_length or 254
   192	        self.fields['username'].max_length = username_max_length
   193	        self.fields['username'].widget.attrs['maxlength'] = username_max_length
   194	        if self.fields['username'].label is None:
   195	            self.fields['username'].label = capfirst(self.username_field.verbose_name)
   196	
   197	    def clean(self):
   198	        username = self.cleaned_data.get('username')
   199	        password = self.cleaned_data.get('password')
   200	
   201	        if username is not None and password:
   202	            self.user_cache = authenticate(self.request, username=username, password=password)
   203	            if self.user_cache is None:
   204	                raise self.get_invalid_login_error()
   205	            else:
   206	                self.confirm_login_allowed(self.user_cache)
   207	
   208	        return self.cleaned_data
   209	
   210	    def confirm_login_allowed(self, user):
   211	        """
   212	        Controls whether the given User may log in. This is a policy setting,
   213	        independent of end-user authentication. This default behavior is to
   214	        allow login by active users, and reject login by inactive users.
   215	
   216	        If the given user cannot log in, this method should raise a
   217	        ``ValidationError``.
   218	
   219	        If the given user may log in, this method should return None.
   220	        """
   221	        if not user.is_active:
   222	            raise ValidationError(
   223	                self.error_messages['inactive'],
   224	                code='inactive',
   225	            )
   226	
   227	    def get_user(self):
   228	        return self.user_cache
   229	
   230	    def get_invalid_login_error(self):
   231	        return ValidationError(
   232	            self.error_messages['invalid_login'],
   233	            code='invalid_login',
   234	            params={'username': self.username_field.verbose_name},
   235	        )
   236	
   237	
   238	class PasswordResetForm(forms.Form):
   239	    email = forms.EmailField(
   240	        label=_("Email"),
   241	        max_length=254,
   242	        widget=forms.EmailInput(attrs={'autocomplete': 'email'})
   243	    )
   244	
   245	    def send_mail(self, subject_template_name, email_template_name,
   246	                  context, from_email, to_email, html_email_template_name=None):
   247	        """
   248	        Send a django.core.mail.EmailMultiAlternatives to `to_email`.
   249	        """
   250	        subject = loader.render_to_string(subject_template_name, context)
   251	        # Email subject *must not* contain newlines
   252	        subject = ''.join(subject.splitlines())
   253	        body = loader.render_to_string(email_template_name, context)
   254	
   255	        email_message = EmailMultiAlternatives(subject, body, from_email, [to_email])
   256	        if html_email_template_name is not None:
   257	            html_email = loader.render_to_string(html_email_template_name, context)
   258	            email_message.attach_alternative(html_email, 'text/html')
   259	
   260	        email_message.send()
   261	
   262	    def get_users(self, email):
   263	        """Given an email, return matching user(s) who should receive a reset.
   264	
   265	        This allows subclasses to more easily customize the default policies
   266	        that prevent inactive users and users with unusable passwords from
   267	        resetting their password.
   268	        """
   269	        email_field_name = UserModel.get_email_field_name()
   270	        active_users = UserModel._default_manager.filter(**{
   271	            '%s__iexact' % email_field_name: email,
   272	            'is_active': True,
   273	        })
   274	        return (
   275	            u for u in active_users
   276	            if u.has_usable_password() and
   277	            _unicode_ci_compare(email, getattr(u, email_field_name))
   278	        )
   279	
   280	    def save(self, domain_override=None,
   281	             subject_template_name='registration/password_reset_subject.txt',
   282	             email_template_name='registration/password_reset_email.html',
   283	             use_https=False, token_generator=default_token_generator,
   284	             from_email=None, request=None, html_email_template_name=None,
   285	             extra_email_context=None):
   286	        """
   287	        Generate a one-use only link for resetting password and send it to the
   288	        user.
   289	        """
   290	        email = self.cleaned_data["email"]
   291	        if not domain_override:
   292	            current_site = get_current_site(request)
   293	            site_name = current_site.name
   294	            domain = current_site.domain
   295	        else:
   296	            site_name = domain = domain_override
   297	        email_field_name = UserModel.get_email_field_name()
   298	        for user in self.get_users(email):
   299	            user_email = getattr(user, email_field_name)
   300	            context = {
   301	                'email': user_email,
   302	                'domain': domain,
   303	                'site_name': site_name,
   304	                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
   305	                'user': user,
   306	                'token': token_generator.make_token(user),
   307	                'protocol': 'https' if use_https else 'http',
   308	                **(extra_email_context or {}),
   309	            }
   310	            self.send_mail(
   311	                subject_template_name, email_template_name, context, from_email,
   312	                user_email, html_email_template_name=html_email_template_name,
   313	            )
   314	
   315	
   316	class SetPasswordForm(forms.Form):
   317	    """
   318	    A form that lets a user change set their password without entering the old
   319	    password
   320	    """
   321	    error_messages = {
   322	        'password_mismatch': _('The two password fields didn’t match.'),
   323	    }
   324	    new_password1 = forms.CharField(
   325	        label=_("New password"),
   326	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
   327	        strip=False,
   328	        help_text=password_validation.password_validators_help_text_html(),
   329	    )
   330	    new_password2 = forms.CharField(
   331	        label=_("New password confirmation"),
   332	        strip=False,
   333	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
   334	    )
   335	
   336	    def __init__(self, user, *args, **kwargs):
   337	        self.user = user
   338	        super().__init__(*args, **kwargs)
   339	
   340	    def clean_new_password2(self):
   341	        password1 = self.cleaned_data.get('new_password1')
   342	        password2 = self.cleaned_data.get('new_password2')
   343	        if password1 and password2:
   344	            if password1 != password2:
   345	                raise ValidationError(
   346	                    self.error_messages['password_mismatch'],
   347	                    code='password_mismatch',
   348	                )
   349	        password_validation.validate_password(password2, self.user)
   350	        return password2
   351	
   352	    def save(self, commit=True):
   353	        password = self.cleaned_data["new_password1"]
   354	        self.user.set_password(password)
   355	        if commit:
   356	            self.user.save()
   357	        return self.user
   358	
   359	
   360	class PasswordChangeForm(SetPasswordForm):
   361	    """
   362	    A form that lets a user change their password by entering their old
   363	    password.
   364	    """
   365	    error_messages = {
   366	        **SetPasswordForm.error_messages,
   367	        'password_incorrect': _("Your old password was entered incorrectly. Please enter it again."),
   368	    }
   369	    old_password = forms.CharField(
   370	        label=_("Old password"),
   371	        strip=False,
   372	        widget=forms.PasswordInput(attrs={'autocomplete': 'current-password', 'autofocus': True}),
   373	    )
   374	
   375	    field_order = ['old_password', 'new_password1', 'new_password2']
   376	
   377	    def clean_old_password(self):
   378	        """
   379	        Validate that the old_password field is correct.
   380	        """
   381	        old_password = self.cleaned_data["old_password"]
   382	        if not self.user.check_password(old_password):
   383	            raise ValidationError(
   384	                self.error_messages['password_incorrect'],
   385	                code='password_incorrect',
   386	            )
   387	        return old_password
   388	
   389	
   390	class AdminPasswordChangeForm(forms.Form):
   391	    """
   392	    A form used to change the password of a user in the admin interface.
   393	    """
   394	    error_messages = {
   395	        'password_mismatch': _('The two password fields didn’t match.'),
   396	    }
   397	    required_css_class = 'required'
   398	    password1 = forms.CharField(
   399	        label=_("Password"),
   400	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password', 'autofocus': True}),
   401	        strip=False,
   402	        help_text=password_validation.password_validators_help_text_html(),
   403	    )
   404	    password2 = forms.CharField(
   405	        label=_("Password (again)"),
   406	        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
   407	        strip=False,
   408	        help_text=_("Enter the same password as before, for verification."),
   409	    )
   410	
   411	    def __init__(self, user, *args, **kwargs):
   412	        self.user = user
   413	        super().__init__(*args, **kwargs)
   414	
   415	    def clean_password2(self):
   416	        password1 = self.cleaned_data.get('password1')
   417	        password2 = self.cleaned_data.get('password2')
   418	        if password1 and password2 and password1 != password2:
   419	            raise ValidationError(
   420	                self.error_messages['password_mismatch'],
   421	                code='password_mismatch',
   422	            )
   423	        password_validation.validate_password(password2, self.user)
   424	        return password2
   425	
   426	    def save(self, commit=True):
   427	        """Save the new password."""
   428	        password = self.cleaned_data["password1"]
   429	        self.user.set_password(password)
   430	        if commit:
   431	            self.user.save()
   432	        return self.user
   433	
   434	    @property
   435	    def changed_data(self):
   436	        data = super().changed_data
   437	        for name in self.fields:
   438	            if name not in data:
   439	                return []
   440	        return ['password']
   441
```

---

## STEP 5

### RESPONSE
```
Now let's look at the template used by the ReadOnlyPasswordHashWidget:
```

### ACTION
```
find /testbed -name "read_only_password_hash.html"
```

### OBSERVATION
```
/testbed/django/contrib/auth/templates/auth/widgets/read_only_password_hash.html
```

---

## STEP 6

### ACTION
```
str_replace_editor view /testbed/django/contrib/auth/templates/auth/widgets/read_only_password_hash.html
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/contrib/auth/templates/auth/widgets/read_only_password_hash.html:
     1	<div{% include 'django/forms/widgets/attrs.html' %}>
     2	{% for entry in summary %}
     3	<strong>{{ entry.label }}</strong>{% if entry.value %}: {{ entry.value }}{% endif %}
     4	{% endfor %}
     5	</div>
     6
```

---

## STEP 7

### RESPONSE
```
Let's also check how the widget is used in the admin:
```

### ACTION
```
grep -r "ReadOnlyPasswordHashField" /testbed
```

### OBSERVATION
```
/testbed/tests/auth_tests/test_forms.py:    PasswordResetForm, ReadOnlyPasswordHashField, ReadOnlyPasswordHashWidget,
/testbed/tests/auth_tests/test_forms.py:        field = ReadOnlyPasswordHashField()
/testbed/docs/topics/auth/customizing.txt:    from django.contrib.auth.forms import ReadOnlyPasswordHashField
/testbed/docs/topics/auth/customizing.txt:        password = ReadOnlyPasswordHashField()
/testbed/docs/topics/auth/customizing.txt:    In older versions, ``ReadOnlyPasswordHashField`` is not
/testbed/docs/releases/3.2.txt:* The ``django.contrib.auth.forms.ReadOnlyPasswordHashField`` form field is now
/testbed/django/contrib/auth/forms.py:class ReadOnlyPasswordHashField(forms.Field):
/testbed/django/contrib/auth/forms.py:    password = ReadOnlyPasswordHashField(
```

---

## STEP 8

### RESPONSE
```
Let's look at how Django renders form fields with labels:
```

### ACTION
```
grep -r "label for=" /testbed/django/forms/templates
```

### OBSERVATION
```
/testbed/django/forms/templates/django/forms/widgets/clearable_file_input.html:<label for="{{ widget.checkbox_id }}">{{ widget.clear_checkbox_label }}</label>{% endif %}<br>
```

---

## STEP 9

### RESPONSE
```
Let's check the BoundField class which is responsible for rendering form fields:
```

### ACTION
```
str_replace_editor view /testbed/django/forms/boundfield.py  --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/forms/boundfield.py:
     1	import datetime
     2	import re
     3	
     4	from django.forms.utils import flatatt, pretty_name
     5	from django.forms.widgets import Textarea, TextInput
     6	from django.utils.functional import cached_property
     7	from django.utils.html import conditional_escape, format_html, html_safe
     8	from django.utils.safestring import mark_safe
     9	from django.utils.translation import gettext_lazy as _
    10	
    11	__all__ = ('BoundField',)
    12	
    13	
    14	@html_safe
    15	class BoundField:
    16	    "A Field plus data"
    17	    def __init__(self, form, field, name):
    18	        self.form = form
    19	        self.field = field
    20	        self.name = name
    21	        self.html_name = form.add_prefix(name)
    22	        self.html_initial_name = form.add_initial_prefix(name)
    23	        self.html_initial_id = form.add_initial_prefix(self.auto_id)
    24	        if self.field.label is None:
    25	            self.label = pretty_name(name)
    26	        else:
    27	            self.label = self.field.label
    28	        self.help_text = field.help_text or ''
    29	
    30	    def __str__(self):
    31	        """Render this field as an HTML widget."""
    32	        if self.field.show_hidden_initial:
    33	            return self.as_widget() + self.as_hidden(only_initial=True)
    34	        return self.as_widget()
    35	
    36	    @cached_property
    37	    def subwidgets(self):
    38	        """
    39	        Most widgets yield a single subwidget, but others like RadioSelect and
    40	        CheckboxSelectMultiple produce one subwidget for each choice.
    41	
    42	        This property is cached so that only one database query occurs when
    43	        rendering ModelChoiceFields.
    44	        """
    45	        id_ = self.field.widget.attrs.get('id') or self.auto_id
    46	        attrs = {'id': id_} if id_ else {}
    47	        attrs = self.build_widget_attrs(attrs)
    48	        return [
    49	            BoundWidget(self.field.widget, widget, self.form.renderer)
    50	            for widget in self.field.widget.subwidgets(self.html_name, self.value(), attrs=attrs)
    51	        ]
    52	
    53	    def __bool__(self):
    54	        # BoundField evaluates to True even if it doesn't have subwidgets.
    55	        return True
    56	
    57	    def __iter__(self):
    58	        return iter(self.subwidgets)
    59	
    60	    def __len__(self):
    61	        return len(self.subwidgets)
    62	
    63	    def __getitem__(self, idx):
    64	        # Prevent unnecessary reevaluation when accessing BoundField's attrs
    65	        # from templates.
    66	        if not isinstance(idx, (int, slice)):
    67	            raise TypeError(
    68	                'BoundField indices must be integers or slices, not %s.'
    69	                % type(idx).__name__
    70	            )
    71	        return self.subwidgets[idx]
    72	
    73	    @property
    74	    def errors(self):
    75	        """
    76	        Return an ErrorList (empty if there are no errors) for this field.
    77	        """
    78	        return self.form.errors.get(self.name, self.form.error_class())
    79	
    80	    def as_widget(self, widget=None, attrs=None, only_initial=False):
    81	        """
    82	        Render the field by rendering the passed widget, adding any HTML
    83	        attributes passed as attrs. If a widget isn't specified, use the
    84	        field's default widget.
    85	        """
    86	        widget = widget or self.field.widget
    87	        if self.field.localize:
    88	            widget.is_localized = True
    89	        attrs = attrs or {}
    90	        attrs = self.build_widget_attrs(attrs, widget)
    91	        if self.auto_id and 'id' not in widget.attrs:
    92	            attrs.setdefault('id', self.html_initial_id if only_initial else self.auto_id)
    93	        return widget.render(
    94	            name=self.html_initial_name if only_initial else self.html_name,
    95	            value=self.value(),
    96	            attrs=attrs,
    97	            renderer=self.form.renderer,
    98	        )
    99	
   100	    def as_text(self, attrs=None, **kwargs):
```

---

## STEP 10

### RESPONSE
```
Let's continue looking at the BoundField class:
```

### ACTION
```
str_replace_editor view /testbed/django/forms/boundfield.py  --view_range 100 200
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/forms/boundfield.py:
   100	    def as_text(self, attrs=None, **kwargs):
   101	        """
   102	        Return a string of HTML for representing this as an <input type="text">.
   103	        """
   104	        return self.as_widget(TextInput(), attrs, **kwargs)
   105	
   106	    def as_textarea(self, attrs=None, **kwargs):
   107	        """Return a string of HTML for representing this as a <textarea>."""
   108	        return self.as_widget(Textarea(), attrs, **kwargs)
   109	
   110	    def as_hidden(self, attrs=None, **kwargs):
   111	        """
   112	        Return a string of HTML for representing this as an <input type="hidden">.
   113	        """
   114	        return self.as_widget(self.field.hidden_widget(), attrs, **kwargs)
   115	
   116	    @property
   117	    def data(self):
   118	        """
   119	        Return the data for this BoundField, or None if it wasn't given.
   120	        """
   121	        return self.field.widget.value_from_datadict(self.form.data, self.form.files, self.html_name)
   122	
   123	    def value(self):
   124	        """
   125	        Return the value for this BoundField, using the initial value if
   126	        the form is not bound or the data otherwise.
   127	        """
   128	        data = self.initial
   129	        if self.form.is_bound:
   130	            data = self.field.bound_data(self.data, data)
   131	        return self.field.prepare_value(data)
   132	
   133	    def label_tag(self, contents=None, attrs=None, label_suffix=None):
   134	        """
   135	        Wrap the given contents in a <label>, if the field has an ID attribute.
   136	        contents should be mark_safe'd to avoid HTML escaping. If contents
   137	        aren't given, use the field's HTML-escaped label.
   138	
   139	        If attrs are given, use them as HTML attributes on the <label> tag.
   140	
   141	        label_suffix overrides the form's label_suffix.
   142	        """
   143	        contents = contents or self.label
   144	        if label_suffix is None:
   145	            label_suffix = (self.field.label_suffix if self.field.label_suffix is not None
   146	                            else self.form.label_suffix)
   147	        # Only add the suffix if the label does not end in punctuation.
   148	        # Translators: If found as last label character, these punctuation
   149	        # characters will prevent the default label_suffix to be appended to the label
   150	        if label_suffix and contents and contents[-1] not in _(':?.!'):
   151	            contents = format_html('{}{}', contents, label_suffix)
   152	        widget = self.field.widget
   153	        id_ = widget.attrs.get('id') or self.auto_id
   154	        if id_:
   155	            id_for_label = widget.id_for_label(id_)
   156	            if id_for_label:
   157	                attrs = {**(attrs or {}), 'for': id_for_label}
   158	            if self.field.required and hasattr(self.form, 'required_css_class'):
   159	                attrs = attrs or {}
   160	                if 'class' in attrs:
   161	                    attrs['class'] += ' ' + self.form.required_css_class
   162	                else:
   163	                    attrs['class'] = self.form.required_css_class
   164	            attrs = flatatt(attrs) if attrs else ''
   165	            contents = format_html('<label{}>{}</label>', attrs, contents)
   166	        else:
   167	            contents = conditional_escape(contents)
   168	        return mark_safe(contents)
   169	
   170	    def css_classes(self, extra_classes=None):
   171	        """
   172	        Return a string of space-separated CSS classes for this field.
   173	        """
   174	        if hasattr(extra_classes, 'split'):
   175	            extra_classes = extra_classes.split()
   176	        extra_classes = set(extra_classes or [])
   177	        if self.errors and hasattr(self.form, 'error_css_class'):
   178	            extra_classes.add(self.form.error_css_class)
   179	        if self.field.required and hasattr(self.form, 'required_css_class'):
   180	            extra_classes.add(self.form.required_css_class)
   181	        return ' '.join(extra_classes)
   182	
   183	    @property
   184	    def is_hidden(self):
   185	        """Return True if this BoundField's widget is hidden."""
   186	        return self.field.widget.is_hidden
   187	
   188	    @property
   189	    def auto_id(self):
   190	        """
   191	        Calculate and return the ID attribute for this BoundField, if the
   192	        associated Form has specified auto_id. Return an empty string otherwise.
   193	        """
   194	        auto_id = self.form.auto_id  # Boolean or string
   195	        if auto_id and '%s' in str(auto_id):
   196	            return auto_id % self.html_name
   197	        elif auto_id:
   198	            return self.html_name
   199	        return ''
   200
```

---

## STEP 11

### RESPONSE
```
Let's look at the Widget class to understand how id_for_label is implemented:
```

### ACTION
```
str_replace_editor view /testbed/django/forms/widgets.py  --view_range 1 100
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/forms/widgets.py:
     1	"""
     2	HTML Widget classes
     3	"""
     4	
     5	import copy
     6	import datetime
     7	import warnings
     8	from collections import defaultdict
     9	from itertools import chain
    10	
    11	from django.forms.utils import to_current_timezone
    12	from django.templatetags.static import static
    13	from django.utils import formats
    14	from django.utils.datastructures import OrderedSet
    15	from django.utils.dates import MONTHS
    16	from django.utils.formats import get_format
    17	from django.utils.html import format_html, html_safe
    18	from django.utils.regex_helper import _lazy_re_compile
    19	from django.utils.safestring import mark_safe
    20	from django.utils.topological_sort import (
    21	    CyclicDependencyError, stable_topological_sort,
    22	)
    23	from django.utils.translation import gettext_lazy as _
    24	
    25	from .renderers import get_default_renderer
    26	
    27	__all__ = (
    28	    'Media', 'MediaDefiningClass', 'Widget', 'TextInput', 'NumberInput',
    29	    'EmailInput', 'URLInput', 'PasswordInput', 'HiddenInput',
    30	    'MultipleHiddenInput', 'FileInput', 'ClearableFileInput', 'Textarea',
    31	    'DateInput', 'DateTimeInput', 'TimeInput', 'CheckboxInput', 'Select',
    32	    'NullBooleanSelect', 'SelectMultiple', 'RadioSelect',
    33	    'CheckboxSelectMultiple', 'MultiWidget', 'SplitDateTimeWidget',
    34	    'SplitHiddenDateTimeWidget', 'SelectDateWidget',
    35	)
    36	
    37	MEDIA_TYPES = ('css', 'js')
    38	
    39	
    40	class MediaOrderConflictWarning(RuntimeWarning):
    41	    pass
    42	
    43	
    44	@html_safe
    45	class Media:
    46	    def __init__(self, media=None, css=None, js=None):
    47	        if media is not None:
    48	            css = getattr(media, 'css', {})
    49	            js = getattr(media, 'js', [])
    50	        else:
    51	            if css is None:
    52	                css = {}
    53	            if js is None:
    54	                js = []
    55	        self._css_lists = [css]
    56	        self._js_lists = [js]
    57	
    58	    def __repr__(self):
    59	        return 'Media(css=%r, js=%r)' % (self._css, self._js)
    60	
    61	    def __str__(self):
    62	        return self.render()
    63	
    64	    @property
    65	    def _css(self):
    66	        css = defaultdict(list)
    67	        for css_list in self._css_lists:
    68	            for medium, sublist in css_list.items():
    69	                css[medium].append(sublist)
    70	        return {medium: self.merge(*lists) for medium, lists in css.items()}
    71	
    72	    @property
    73	    def _js(self):
    74	        return self.merge(*self._js_lists)
    75	
    76	    def render(self):
    77	        return mark_safe('\n'.join(chain.from_iterable(getattr(self, 'render_' + name)() for name in MEDIA_TYPES)))
    78	
    79	    def render_js(self):
    80	        return [
    81	            format_html(
    82	                '<script src="{}"></script>',
    83	                self.absolute_path(path)
    84	            ) for path in self._js
    85	        ]
    86	
    87	    def render_css(self):
    88	        # To keep rendering order consistent, we can't just iterate over items().
    89	        # We need to sort the keys, and iterate over the sorted list.
    90	        media = sorted(self._css)
    91	        return chain.from_iterable([
    92	            format_html(
    93	                '<link href="{}" type="text/css" media="{}" rel="stylesheet">',
    94	                self.absolute_path(path), medium
    95	            ) for path in self._css[medium]
    96	        ] for medium in media)
    97	
    98	    def absolute_path(self, path):
    99	        """
   100	        Given a relative or absolute path to a static asset, return an absolute
```

---

## STEP 12

### RESPONSE
```
Let's continue looking at the Widget class:
```

### ACTION
```
str_replace_editor view /testbed/django/forms/widgets.py  --view_range 200 300
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/django/forms/widgets.py:
   200	    needs_multipart_form = False  # Determines does this widget need multipart form
   201	    is_localized = False
   202	    is_required = False
   203	    supports_microseconds = True
   204	
   205	    def __init__(self, attrs=None):
   206	        self.attrs = {} if attrs is None else attrs.copy()
   207	
   208	    def __deepcopy__(self, memo):
   209	        obj = copy.copy(self)
   210	        obj.attrs = self.attrs.copy()
   211	        memo[id(self)] = obj
   212	        return obj
   213	
   214	    @property
   215	    def is_hidden(self):
   216	        return self.input_type == 'hidden' if hasattr(self, 'input_type') else False
   217	
   218	    def subwidgets(self, name, value, attrs=None):
   219	        context = self.get_context(name, value, attrs)
   220	        yield context['widget']
   221	
   222	    def format_value(self, value):
   223	        """
   224	        Return a value as it should appear when rendered in a template.
   225	        """
   226	        if value == '' or value is None:
   227	            return None
   228	        if self.is_localized:
   229	            return formats.localize_input(value)
   230	        return str(value)
   231	
   232	    def get_context(self, name, value, attrs):
   233	        return {
   234	            'widget': {
   235	                'name': name,
   236	                'is_hidden': self.is_hidden,
   237	                'required': self.is_required,
   238	                'value': self.format_value(value),
   239	                'attrs': self.build_attrs(self.attrs, attrs),
   240	                'template_name': self.template_name,
   241	            },
   242	        }
   243	
   244	    def render(self, name, value, attrs=None, renderer=None):
   245	        """Render the widget as an HTML string."""
   246	        context = self.get_context(name, value, attrs)
   247	        return self._render(self.template_name, context, renderer)
   248	
   249	    def _render(self, template_name, context, renderer=None):
   250	        if renderer is None:
   251	            renderer = get_default_renderer()
   252	        return mark_safe(renderer.render(template_name, context))
   253	
   254	    def build_attrs(self, base_attrs, extra_attrs=None):
   255	        """Build an attribute dictionary."""
   256	        return {**base_attrs, **(extra_attrs or {})}
   257	
   258	    def value_from_datadict(self, data, files, name):
   259	        """
   260	        Given a dictionary of data and this widget's name, return the value
   261	        of this widget or None if it's not provided.
   262	        """
   263	        return data.get(name)
   264	
   265	    def value_omitted_from_data(self, data, files, name):
   266	        return name not in data
   267	
   268	    def id_for_label(self, id_):
   269	        """
   270	        Return the HTML ID attribute of this Widget for use by a <label>,
   271	        given the ID of the field. Return None if no ID is available.
   272	
   273	        This hook is necessary because some widgets have multiple HTML
   274	        elements and, thus, multiple IDs. In that case, this method should
   275	        return an ID value that corresponds to the first ID in the widget's
   276	        tags.
   277	        """
   278	        return id_
   279	
   280	    def use_required_attribute(self, initial):
   281	        return not self.is_hidden
   282	
   283	
   284	class Input(Widget):
   285	    """
   286	    Base class for all <input> widgets.
   287	    """
   288	    input_type = None  # Subclasses must define this.
   289	    template_name = 'django/forms/widgets/input.html'
   290	
   291	    def __init__(self, attrs=None):
   292	        if attrs is not None:
   293	            attrs = attrs.copy()
   294	            self.input_type = attrs.pop('type', self.input_type)
   295	        super().__init__(attrs)
   296	
   297	    def get_context(self, name, value, attrs):
   298	        context = super().get_context(name, value, attrs)
   299	        context['widget']['type'] = self.input_type
   300	        return context
```

---

## STEP 13

### RESPONSE
```
Now that we understand how the label_tag method works and how it uses id_for_label, let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce_issue.py --file_text 'from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
from django.forms import Form, Field
from django.forms.boundfield import BoundField

# Create a simple form with a ReadOnlyPasswordHashWidget
class TestForm(Form):
    password = Field(widget=ReadOnlyPasswordHashWidget())

# Create an instance of the form
form = TestForm()

# Get the BoundField for the password field
bound_field = BoundField(form, form.fields['"'"'password'"'"'], '"'"'password'"'"')

# Print the label tag HTML
print("Label tag HTML:")
print(bound_field.label_tag())

# Print the widget'"'"'s id_for_label method result
widget = form.fields['"'"'password'"'"'].widget
id_ = widget.attrs.get('"'"'id'"'"') or bound_field.auto_id
print("\nWidget id_for_label result:")
print(f"id_: {id_}")
print(f"id_for_label: {widget.id_for_label(id_)}")

# The issue is that the label tag has a '"'"'for'"'"' attribute pointing to an ID,
# but the widget doesn'"'"'t render an input element with that ID.
print("\nWidget HTML:")
print(bound_field.as_widget())'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce_issue.py
```

---

## STEP 14

### RESPONSE
```
Let's run the script to reproduce the issue:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
ERROR:
  Traceback (most recent call last):
    File "reproduce_issue.py", line 1, in <module>
      from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
    File "/testbed/django/contrib/auth/forms.py", line 10, in <module>
      from django.contrib.auth.models import User
    File "/testbed/django/contrib/auth/models.py", line 3, in <module>
      from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
    File "/testbed/django/contrib/auth/base_user.py", line 47, in <module>
      class AbstractBaseUser(models.Model):
    File "/testbed/django/db/models/base.py", line 108, in __new__
      app_config = apps.get_containing_app_config(module)
    File "/testbed/django/apps/registry.py", line 253, in get_containing_app_config
      self.check_apps_ready()
    File "/testbed/django/apps/registry.py", line 135, in check_apps_ready
      settings.INSTALLED_APPS
    File "/testbed/django/conf/__init__.py", line 69, in __getattr__
      self._setup(name)
    File "/testbed/django/conf/__init__.py", line 50, in _setup
      raise ImproperlyConfigured(
  django.core.exceptions.ImproperlyConfigured: Requested setting INSTALLED_APPS, but settings are not configured. You must either define the environment variable DJANGO_SETTINGS_MODULE or call settings.configure() before accessing settings.
```

---

## STEP 15

### RESPONSE
```
We need to configure Django settings before running our script:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce_issue.py   --old_str 'from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
from django.forms import Form, Field
from django.forms.boundfield import BoundField

# Create a simple form with a ReadOnlyPasswordHashWidget
class TestForm(Form):
    password = Field(widget=ReadOnlyPasswordHashWidget())

# Create an instance of the form
form = TestForm()

# Get the BoundField for the password field
bound_field = BoundField(form, form.fields['"'"'password'"'"'], '"'"'password'"'"')

# Print the label tag HTML
print("Label tag HTML:")
print(bound_field.label_tag())

# Print the widget'"'"'s id_for_label method result
widget = form.fields['"'"'password'"'"'].widget
id_ = widget.attrs.get('"'"'id'"'"') or bound_field.auto_id
print("\nWidget id_for_label result:")
print(f"id_: {id_}")
print(f"id_for_label: {widget.id_for_label(id_)}")

# The issue is that the label tag has a '"'"'for'"'"' attribute pointing to an ID,
# but the widget doesn'"'"'t render an input element with that ID.
print("\nWidget HTML:")
print(bound_field.as_widget())' --new_str 'import os
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DEBUG=True,
    INSTALLED_APPS=[
        '"'"'django.contrib.auth'"'"',
        '"'"'django.contrib.contenttypes'"'"',
    ],
    TEMPLATES=[{
        '"'"'BACKEND'"'"': '"'"'django.template.backends.django.DjangoTemplates'"'"',
        '"'"'DIRS'"'"': [],
        '"'"'APP_DIRS'"'"': True,
        '"'"'OPTIONS'"'"': {
            '"'"'context_processors'"'"': [
                '"'"'django.template.context_processors.debug'"'"',
                '"'"'django.template.context_processors.request'"'"',
            ],
        },
    }],
)

django.setup()

from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
from django.forms import Form, Field
from django.forms.boundfield import BoundField

# Create a simple form with a ReadOnlyPasswordHashWidget
class TestForm(Form):
    password = Field(widget=ReadOnlyPasswordHashWidget())

# Create an instance of the form
form = TestForm(auto_id='"'"'id_%s'"'"')  # Enable auto_id to generate IDs

# Get the BoundField for the password field
bound_field = BoundField(form, form.fields['"'"'password'"'"'], '"'"'password'"'"')

# Print the label tag HTML
print("Label tag HTML:")
print(bound_field.label_tag())

# Print the widget'"'"'s id_for_label method result
widget = form.fields['"'"'password'"'"'].widget
id_ = widget.attrs.get('"'"'id'"'"') or bound_field.auto_id
print("\nWidget id_for_label result:")
print(f"id_: {id_}")
print(f"id_for_label: {widget.id_for_label(id_)}")

# The issue is that the label tag has a '"'"'for'"'"' attribute pointing to an ID,
# but the widget doesn'"'"'t render an input element with that ID.
print("\nWidget HTML:")
print(bound_field.as_widget())'
```

### OBSERVATION
```
The file /testbed/reproduce_issue.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce_issue.py:
     1	import os
     2	import django
     3	from django.conf import settings
     4	
     5	# Configure Django settings
     6	settings.configure(
     7	    DEBUG=True,
     8	    INSTALLED_APPS=[
     9	        'django.contrib.auth',
    10	        'django.contrib.contenttypes',
    11	    ],
    12	    TEMPLATES=[{
    13	        'BACKEND': 'django.template.backends.django.DjangoTemplates',
    14	        'DIRS': [],
    15	        'APP_DIRS': True,
    16	        'OPTIONS': {
    17	            'context_processors': [
    18	                'django.template.context_processors.debug',
    19	                'django.template.context_processors.request',
    20	            ],
    21	        },
    22	    }],
    23	)
    24	
    25	django.setup()
    26	
    27	from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
    28	from django.forms import Form, Field
    29	from django.forms.boundfield import BoundField
    30	
    31	# Create a simple form with a ReadOnlyPasswordHashWidget
    32	class TestForm(Form):
    33	    password = Field(widget=ReadOnlyPasswordHashWidget())
    34	
    35	# Create an instance of the form
    36	form = TestForm(auto_id='id_%s')  # Enable auto_id to generate IDs
    37	
    38	# Get the BoundField for the password field
    39	bound_field = BoundField(form, form.fields['password'], 'password')
    40	
    41	# Print the label tag HTML
    42	print("Label tag HTML:")
    43	print(bound_field.label_tag())
    44	
    45	# Print the widget's id_for_label method result
    46	widget = form.fields['password'].widget
    47	id_ = widget.attrs.get('id') or bound_field.auto_id
    48	print("\nWidget id_for_label result:")
    49	print(f"id_: {id_}")
    50	print(f"id_for_label: {widget.id_for_label(id_)}")
    51	
    52	# The issue is that the label tag has a 'for' attribute pointing to an ID,
    53	# but the widget doesn't render an input element with that ID.
    54	print("\nWidget HTML:")
    55	print(bound_field.as_widget())
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 16

### RESPONSE
```
Let's run the updated script:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Label tag HTML:
<label for="id_password">Password:</label>

Widget id_for_label result:
id_: id_password
id_for_label: id_password

Widget HTML:
<div required id="id_password">

<strong>No password set.</strong>

</div>
```

---

## STEP 17

### RESPONSE
```
Now we can see the issue clearly. The label tag has a `for="id_password"` attribute, but the widget renders a `<div>` element with the same ID, not an input element. According to HTML standards, the `for` attribute on a label should point to a labelable element (like an input), not a div.

Let's fix the issue by modifying the ReadOnlyPasswordHashWidget class to override the id_for_label method to return None, which will prevent the label from having a 'for' attribute:
```

### ACTION
```
str_replace_editor str_replace /testbed/django/contrib/auth/forms.py   --old_str 'class ReadOnlyPasswordHashWidget(forms.Widget):
    template_name = '"'"'auth/widgets/read_only_password_hash.html'"'"'
    read_only = True

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        summary = []
        if not value or value.startswith(UNUSABLE_PASSWORD_PREFIX):
            summary.append({'"'"'label'"'"': gettext("No password set.")})
        else:
            try:
                hasher = identify_hasher(value)
            except ValueError:
                summary.append({'"'"'label'"'"': gettext("Invalid password format or unknown hashing algorithm.")})
            else:
                for key, value_ in hasher.safe_summary(value).items():
                    summary.append({'"'"'label'"'"': gettext(key), '"'"'value'"'"': value_})
        context['"'"'summary'"'"'] = summary
        return context' --new_str 'class ReadOnlyPasswordHashWidget(forms.Widget):
    template_name = '"'"'auth/widgets/read_only_password_hash.html'"'"'
    read_only = True

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        summary = []
        if not value or value.startswith(UNUSABLE_PASSWORD_PREFIX):
            summary.append({'"'"'label'"'"': gettext("No password set.")})
        else:
            try:
                hasher = identify_hasher(value)
            except ValueError:
                summary.append({'"'"'label'"'"': gettext("Invalid password format or unknown hashing algorithm.")})
            else:
                for key, value_ in hasher.safe_summary(value).items():
                    summary.append({'"'"'label'"'"': gettext(key), '"'"'value'"'"': value_})
        context['"'"'summary'"'"'] = summary
        return context
        
    def id_for_label(self, id_):
        """
        Return None to prevent the label from having a '"'"'for'"'"' attribute,
        as this widget renders a div, not a labelable element.
        """
        return None'
```

### OBSERVATION
```
The file /testbed/django/contrib/auth/forms.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/django/contrib/auth/forms.py:
    28	    2.11.2(B)(2).
    29	    """
    30	    return unicodedata.normalize('NFKC', s1).casefold() == unicodedata.normalize('NFKC', s2).casefold()
    31	
    32	
    33	class ReadOnlyPasswordHashWidget(forms.Widget):
    34	    template_name = 'auth/widgets/read_only_password_hash.html'
    35	    read_only = True
    36	
    37	    def get_context(self, name, value, attrs):
    38	        context = super().get_context(name, value, attrs)
    39	        summary = []
    40	        if not value or value.startswith(UNUSABLE_PASSWORD_PREFIX):
    41	            summary.append({'label': gettext("No password set.")})
    42	        else:
    43	            try:
    44	                hasher = identify_hasher(value)
    45	            except ValueError:
    46	                summary.append({'label': gettext("Invalid password format or unknown hashing algorithm.")})
    47	            else:
    48	                for key, value_ in hasher.safe_summary(value).items():
    49	                    summary.append({'label': gettext(key), 'value': value_})
    50	        context['summary'] = summary
    51	        return context
    52	        
    53	    def id_for_label(self, id_):
    54	        """
    55	        Return None to prevent the label from having a 'for' attribute,
    56	        as this widget renders a div, not a labelable element.
    57	        """
    58	        return None
    59	
    60	
    61	class ReadOnlyPasswordHashField(forms.Field):
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 18

### RESPONSE
```
Now let's run our script again to verify that the fix works:
```

### ACTION
```
cd /testbed && python reproduce_issue.py
```

### OBSERVATION
```
Label tag HTML:
<label>Password:</label>

Widget id_for_label result:
id_: id_password
id_for_label: None

Widget HTML:
<div required id="id_password">

<strong>No password set.</strong>

</div>
```

---

## STEP 19

### RESPONSE
```
Great! The fix works. The label no longer has a 'for' attribute, which is the correct behavior since the widget renders a div, not a labelable element.

Let's create a more comprehensive test script to verify our fix in a more realistic scenario:
```

### ACTION
```
str_replace_editor create /testbed/test_fix.py --file_text 'import os
import django
from django.conf import settings

# Configure Django settings
settings.configure(
    DEBUG=True,
    INSTALLED_APPS=[
        '"'"'django.contrib.auth'"'"',
        '"'"'django.contrib.contenttypes'"'"',
        '"'"'django.contrib.admin'"'"',
    ],
    TEMPLATES=[{
        '"'"'BACKEND'"'"': '"'"'django.template.backends.django.DjangoTemplates'"'"',
        '"'"'DIRS'"'"': [],
        '"'"'APP_DIRS'"'"': True,
        '"'"'OPTIONS'"'"': {
            '"'"'context_processors'"'"': [
                '"'"'django.template.context_processors.debug'"'"',
                '"'"'django.template.context_processors.request'"'"',
                '"'"'django.contrib.auth.context_processors.auth'"'"',
            ],
        },
    }],
)

django.setup()

from django.contrib.auth.forms import UserChangeForm, ReadOnlyPasswordHashWidget
from django.contrib.auth.models import User

# Create a user
user = User(username='"'"'testuser'"'"')
user.set_password('"'"'password123'"'"')

# Create a UserChangeForm instance
form = UserChangeForm(instance=user)

# Get the password field
password_field = form['"'"'password'"'"']

# Print the label tag HTML
print("Label tag HTML:")
print(password_field.label_tag())

# Print the widget'"'"'s id_for_label method result
widget = form.fields['"'"'password'"'"'].widget
id_ = widget.attrs.get('"'"'id'"'"') or password_field.auto_id
print("\nWidget id_for_label result:")
print(f"id_: {id_}")
print(f"id_for_label: {widget.id_for_label(id_)}")

# Print the widget HTML
print("\nWidget HTML:")
print(password_field.as_widget())

# Verify that the fix works as expected
assert widget.id_for_label(id_) is None, "id_for_label should return None"
assert '"'"'for='"'"' not in password_field.label_tag(), "Label tag should not have a '"'"'for'"'"' attribute"

print("\nAll tests passed! The fix works correctly.")'
```

### OBSERVATION
```
File created successfully at: /testbed/test_fix.py
```

---

## STEP 20

### RESPONSE
```
Let's run the test script:
```

### ACTION
```
cd /testbed && python test_fix.py
```

### OBSERVATION
```
Label tag HTML:
<label>Password:</label>

Widget id_for_label result:
id_: id_password
id_for_label: None

Widget HTML:
<div disabled id="id_password">

<strong>algorithm</strong>: pbkdf2_sha256

<strong>iterations</strong>: 320000

<strong>salt</strong>: kH21Ty****************

<strong>hash</strong>: Ou/wHV**************************************

</div>

All tests passed! The fix works correctly.
```

---

## STEP 21

### RESPONSE
```
Perfect! Our fix works correctly in a more realistic scenario with the UserChangeForm.

## Summary of the changes

1. We identified the issue: The ReadOnlyPasswordHashWidget was rendering a div element, but the label was still getting a 'for' attribute pointing to that div. According to HTML standards, the 'for' attribute should only point to labelable elements like inputs, not divs.

2. We fixed the issue by overriding the id_for_label method in the ReadOnlyPasswordHashWidget class to return None, which prevents the label from having a 'for' attribute.

3. We verified that our fix works correctly in both a simple test case and a more realistic scenario with the UserChangeForm.

This is a minimal change that addresses the issue described in the PR description without modifying any test files. The fix ensures that the label for the ReadOnlyPasswordHashWidget doesn't have a 'for' attribute, which is the correct behavior since there's no labelable element for the widget.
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
diff --git a/django/contrib/auth/forms.py b/django/contrib/auth/forms.py
index 20d8922799..4ed1d6f252 100644
--- a/django/contrib/auth/forms.py
+++ b/django/contrib/auth/forms.py
@@ -49,6 +49,13 @@ class ReadOnlyPasswordHashWidget(forms.Widget):
                     summary.append({'label': gettext(key), 'value': value_})
         context['summary'] = summary
         return context
+        
+    def id_for_label(self, id_):
+        """
+        Return None to prevent the label from having a 'for' attribute,
+        as this widget renders a div, not a labelable element.
+        """
+        return None
 
 
 class ReadOnlyPasswordHashField(forms.Field):
diff --git a/reproduce_issue.py b/reproduce_issue.py
new file mode 100644
index 0000000000..9771e95edd
--- /dev/null
+++ b/reproduce_issue.py
@@ -0,0 +1,55 @@
+import os
+import django
+from django.conf import settings
+
+# Configure Django settings
+settings.configure(
+    DEBUG=True,
+    INSTALLED_APPS=[
+        'django.contrib.auth',
+        'django.contrib.contenttypes',
+    ],
+    TEMPLATES=[{
+        'BACKEND': 'django.template.backends.django.DjangoTemplates',
+        'DIRS': [],
+        'APP_DIRS': True,
+        'OPTIONS': {
+            'context_processors': [
+                'django.template.context_processors.debug',
+                'django.template.context_processors.request',
+            ],
+        },
+    }],
+)
+
+django.setup()
+
+from django.contrib.auth.forms import ReadOnlyPasswordHashWidget
+from django.forms import Form, Field
+from django.forms.boundfield import BoundField
+
+# Create a simple form with a ReadOnlyPasswordHashWidget
+class TestForm(Form):
+    password = Field(widget=ReadOnlyPasswordHashWidget())
+
+# Create an instance of the form
+form = TestForm(auto_id='id_%s')  # Enable auto_id to generate IDs
+
+# Get the BoundField for the password field
+bound_field = BoundField(form, form.fields['password'], 'password')
+
+# Print the label tag HTML
+print("Label tag HTML:")
+print(bound_field.label_tag())
+
+# Print the widget's id_for_label method result
+widget = form.fields['password'].widget
+id_ = widget.attrs.get('id') or bound_field.auto_id
+print("\nWidget id_for_label result:")
+print(f"id_: {id_}")
+print(f"id_for_label: {widget.id_for_label(id_)}")
+
+# The issue is that the label tag has a 'for' attribute pointing to an ID,
+# but the widget doesn't render an input element with that ID.
+print("\nWidget HTML:")
+print(bound_field.as_widget())
\ No newline at end of file
diff --git a/test_fix.py b/test_fix.py
new file mode 100644
index 0000000000..6df3cc16d2
--- /dev/null
+++ b/test_fix.py
@@ -0,0 +1,61 @@
+import os
+import django
+from django.conf import settings
+
+# Configure Django settings
+settings.configure(
+    DEBUG=True,
+    INSTALLED_APPS=[
+        'django.contrib.auth',
+        'django.contrib.contenttypes',
+        'django.contrib.admin',
+    ],
+    TEMPLATES=[{
+        'BACKEND': 'django.template.backends.django.DjangoTemplates',
+        'DIRS': [],
+        'APP_DIRS': True,
+        'OPTIONS': {
+            'context_processors': [
+                'django.template.context_processors.debug',
+                'django.template.context_processors.request',
+                'django.contrib.auth.context_processors.auth',
+            ],
+        },
+    }],
+)
+
+django.setup()
+
+from django.contrib.auth.forms import UserChangeForm, ReadOnlyPasswordHashWidget
+from django.contrib.auth.models import User
+
+# Create a user
+user = User(username='testuser')
+user.set_password('password123')
+
+# Create a UserChangeForm instance
+form = UserChangeForm(instance=user)
+
+# Get the password field
+password_field = form['password']
+
+# Print the label tag HTML
+print("Label tag HTML:")
+print(password_field.label_tag())
+
+# Print the widget's id_for_label method result
+widget = form.fields['password'].widget
+id_ = widget.attrs.get('id') or password_field.auto_id
+print("\nWidget id_for_label result:")
+print(f"id_: {id_}")
+print(f"id_for_label: {widget.id_for_label(id_)}")
+
+# Print the widget HTML
+print("\nWidget HTML:")
+print(password_field.as_widget())
+
+# Verify that the fix works as expected
+assert widget.id_for_label(id_) is None, "id_for_label should return None"
+assert 'for=' not in password_field.label_tag(), "Label tag should not have a 'for' attribute"
+
+print("\nAll tests passed! The fix works correctly.")
\ No newline at end of file

</diff>
```

---

## STEP 22

### RESPONSE
```
Let's remove the test scripts:
```

### ACTION
```
rm /testbed/reproduce_issue.py /testbed/test_fix.py
```

---

## STEP 23

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/django/contrib/auth/forms.py b/django/contrib/auth/forms.py
index 20d8922799..4ed1d6f252 100644
--- a/django/contrib/auth/forms.py
+++ b/django/contrib/auth/forms.py
@@ -49,6 +49,13 @@ class ReadOnlyPasswordHashWidget(forms.Widget):
                     summary.append({'label': gettext(key), 'value': value_})
         context['summary'] = summary
         return context
+        
+    def id_for_label(self, id_):
+        """
+        Return None to prevent the label from having a 'for' attribute,
+        as this widget renders a div, not a labelable element.
+        """
+        return None
 
 
 class ReadOnlyPasswordHashField(forms.Field):

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/django/contrib/auth/forms.py b/django/contrib/auth/forms.py
--- a/django/contrib/auth/forms.py
+++ b/django/contrib/auth/forms.py
@@ -50,6 +50,9 @@ def get_context(self, name, value, attrs):
         context['summary'] = summary
         return context
 
+    def id_for_label(self, id_):
+        return None
+
 
 class ReadOnlyPasswordHashField(forms.Field):
     widget = ReadOnlyPasswordHashWidget

```


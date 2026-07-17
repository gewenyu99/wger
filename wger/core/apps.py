# This file is part of wger Workout Manager.
#
# wger Workout Manager is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# wger Workout Manager is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License

# Django
from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'wger.core'
    verbose_name = 'Core'

    def ready(self):
        import atexit

        import posthog
        from django.conf import settings

        import wger.core.signals
        import wger.core.checks

        posthog_client = posthog.Posthog(
            project_api_key=settings.POSTHOG_PROJECT_TOKEN,
            host=settings.POSTHOG_HOST,
            enable_exception_autocapture=True,
        )
        if settings.POSTHOG_DISABLED:
            posthog_client.disabled = True
        if settings.DEBUG:
            posthog_client.debug = True

        posthog.default_client = posthog_client
        atexit.register(posthog_client.shutdown)

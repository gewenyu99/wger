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

# Standard Library
import atexit

# Django
from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'wger.core'
    verbose_name = 'Core'

    def ready(self):
        import wger.core.signals
        import wger.core.checks

        from django.conf import settings
        from posthog import Posthog

        global posthog_client
        token = getattr(settings, 'POSTHOG_PROJECT_TOKEN', '')
        host = getattr(settings, 'POSTHOG_HOST', '')
        if not token or not host:
            if settings.DEBUG:
                missing = 'POSTHOG_PROJECT_TOKEN' if not token else 'POSTHOG_HOST'
                raise RuntimeError(
                    f'{missing} variable required by PostHog is missing or un-configured, '
                    f'this causes events to be silently missed. This error stops appearing '
                    f'once {missing} is configured'
                )
            posthog_client = None
            settings.POSTHOG_MW_CAPTURE_EXCEPTIONS = False
            return

        posthog_client = Posthog(
            project_api_key=token,
            host=host,
            enable_exception_autocapture=True,
        )
        settings.POSTHOG_MW_CLIENT = posthog_client
        atexit.register(posthog_client.shutdown)

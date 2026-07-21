# -*- coding: utf-8 -*-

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

# Third Party
import posthog
from django.apps import AppConfig
from django.conf import settings


posthog_client = None


class ConfigConfig(AppConfig):
    name = 'wger.config'
    verbose_name = 'Config'

    def ready(self):
        global posthog_client

        if settings.POSTHOG_PROJECT_TOKEN and settings.POSTHOG_HOST:
            posthog_client = posthog.Posthog(
                project_api_key=settings.POSTHOG_PROJECT_TOKEN,
                host=settings.POSTHOG_HOST,
                enable_exception_autocapture=True,
            )
            settings.POSTHOG_MW_CLIENT = posthog_client
            atexit.register(posthog_client.shutdown)
        else:
            settings.POSTHOG_MW_CAPTURE_EXCEPTIONS = False

        import wger.config.signals  # noqa: F401

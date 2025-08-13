"""Global configuration for the webauth app."""

from webauth.models import AppConfig

config = AppConfig.from_jsonfile("config.json")

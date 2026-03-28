"""
Written by b5050d
3/28/2026

User interface for the Time Keeper application.
"""

import os
from time_keeper.routes import set_up_routes
from flask import Flask


class AppBuilder:
    def __init__(self):
        self._define_variables()

        self._create_app()
        self._set_up_routes()

    def _define_variables(self):
        currdir = os.path.dirname(os.path.abspath(__file__))
        self.static_folder = os.path.join(currdir, "static")
        self.template_folder = os.path.join(currdir, "templates")

        self.PORT = 4000

    def _create_app(self):
        self.app = Flask(
            __name__,
            static_folder=self.static_folder,
            template_folder=self.template_folder,
        )

    def _set_up_routes(self):
        set_up_routes(self.app)

    def run_app(self):
        self.app.run(host="0.0.0.0", port=self.PORT)

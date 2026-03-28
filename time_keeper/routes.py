"""
Written by b5050d
3/28/2026

Routes for the Time Keeper UI
"""

from flask import request, render_template
from time_keeper.get_session import get_session
from time_keeper.project_access import ProjectRepository


def set_up_routes(app):
    @app.route("/", methods=["GET"])
    def home():
        with get_session() as session:
            repo = ProjectRepository(session)
            all_projects = repo.get_all()
        return render_template("home.html", projects=all_projects)

    @app.route("/projects", methods=["GET"])
    def projects():
        with get_session() as session:
            repo = ProjectRepository(session)
            all_projects = repo.get_all()
        return render_template("projects.html", projects=all_projects)
    
    @app.route("/session/start", methods=["POST"])
    def start_session():
        # Can only start a session if there is not already an active session.

        # TODO - Check if there is an active session. If there is, return an error.
        pass


    @app.route("/session/stop", methods=["POST"])
    def stop_session():
        # Can only stop a session if there is an active session.

        # TODO - Check if there is an active session for this project. If there is not, return an error.
        pass


    
    # @app.route("/create_project", methods=["POST"])
    # def create_project():
    #     data = request.get_json()
    #     project_name = data.get("project_name")
    #     if not project_name:
    #         return {"error": "Project name is required"}, 400

    #     # Create a project

    # @app.route("/get_project_data")
    # def get_project_data():
    #     project_id = request.args.get("project_id")
    #     if not project_id:
    #         return {"error": "Project ID is required"}, 400

    #     # Get project data

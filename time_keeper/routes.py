"""
Written by b5050d
3/28/2026

Routes for the Time Keeper UI
"""

from flask import request, render_template
from time_keeper.get_session import get_session
from time_keeper.project_access import ProjectRepository
from time_keeper.session_access import SessionRepository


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
        data = request.get_json()
        project_name = data.get("project_name")
        if not project_name:
            return {"error": "Project name is required"}, 400

        # Can only start a session if there is not already an active session.
        with get_session() as session:

            # Check if there is an active session. If there is, return an error.
            repo = SessionRepository(session)
            result = repo.are_there_open_sessions()
            if result:
                return {
                    "error": "There is already an active session. Please stop the active session before starting a new one."
                }, 409

            proj_repo = ProjectRepository(session)
            project = proj_repo.get_by_name(project_name)

            if not project:
                return {"error": "Project with that name does not exist"}, 404

            # Create a new session for the project
            new_session = repo.open_session(project.project_id)
        return {
            "message": "Session started successfully",
            "session_id": new_session.session_id,
        }, 201

    @app.route("/session/stop", methods=["POST"])
    def stop_session():
        data = request.get_json()
        project_name = data.get("project_name")

        if not project_name:
            return {"error": "Project name is required"}, 400

        session_comments = data.get("session_comments")

        # Can only stop a session if there is an active session.
        with get_session() as session:
            project_repo = ProjectRepository(session)
            project = project_repo.get_by_name(project_name)
            if not project:
                return {"error": "Project with that name does not exist"}, 404

            session_repo = SessionRepository(session)
            result = session_repo.is_there_open_session(project.project_id)
            if not result:
                return {
                    "error": "There is no active session for that project. Please start a session before trying to stop it."
                }, 409

            open_session = session_repo.get_open_session(project.project_id)
            session_repo.close_session(open_session.session_id, notes=session_comments)

        return {"message": "Session stopped successfully"}, 200

    @app.route("/session/status", methods=["GET"])
    def session_status():

        to_return = {}
        to_return["active"] = False
        to_return["project_name"] = None
        to_return["start_time"] = None

        # TODO - Check if there is an active session

        # TODO - If there is an active session:
        # Return the project name + start time
        to_return["active"] = True

        # TODO - If there is not an active session:
        # Find the most recent sessions project and return that information

    @app.route("/create_project", methods=["POST"])
    def create_project():
        data = request.get_json()
        project_name = data.get("project_name")
        if not project_name:
            return {"error": "Project name is required"}, 400

        with get_session() as session:
            repo = ProjectRepository(session)
            if repo.does_project_exist(project_name):
                return {"error": "A project with that name already exists"}, 409
            project = repo.create(project_name)

        return {
            "project_id": project.project_id,
            "project_name": project.project_name,
        }, 201

    @app.route("/project/<project_id>")
    def project_page(project_id):
        # Get project data for project_id
        with get_session() as session:
            repo = ProjectRepository(session)
            project = repo.get_by_id(project_id)

            # TODO - Handle a case where the project id does not lead to a project

            # Get all the sessions for the found project
            session_repo = SessionRepository(session)
            sessions = session_repo.get_all_sessions_per_project_id(project.project_id)

            total_hours = sum(
                s.session_duration for s in sessions if s.session_duration is not None
            )
            total_hours = round(total_hours, 2)

        return render_template(
            "project.html", project=project, sessions=sessions, total_hours=total_hours
        )

    @app.route("/project/<project_id>/delete", methods=["POST"])
    def delete_project(project_id):
        # Delete the project with the given project_id
        with get_session() as session:
            repo = ProjectRepository(session)
            project = repo.get_by_id(project_id)
            # TODO - Handle a case where the project id does not lead to a project

            repo.delete_project(project.project_id)

        return {"message": "Project deleted successfully"}, 200

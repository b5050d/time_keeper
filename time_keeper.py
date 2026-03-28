"""
Written by: b5050d
3/8/2026

Time Keeper Entry Point
"""

import argparse
from time_keeper.project_access import ProjectRepository
from time_keeper.session_access import SessionRepository
from time_keeper.get_session import get_session
from sqlalchemy.exc import OperationalError


def cmd_begin(args):
    print(f"Starting timer for project: {args.project}")
    if not args.project:
        print("Error: Project name is required.")
        return

    with get_session() as session:
        prorep = ProjectRepository(session)
        sesrep = SessionRepository(session)

        # TODO - Add the project to the repo if it does not exist
        if not prorep.does_project_exist(args.project):
            prorep.create(args.project)

        # TODO - Get the project object
        project = prorep.get_by_name(args.project)

        # TODO - Check that there are no open sessions across all projects
        if sesrep.are_there_open_sessions():
            print("Error: There are already open sessions for other projects.")
            return

        # TODO - Create a new session for the project
        session = sesrep.open_session(project.project_id)


def cmd_end(args):
    print(f"Stopping timer for project: {args.project}")
    if args.message:
        print(f"Note: {args.message}")

    with get_session() as session:
        prorep = ProjectRepository(session)
        sesrep = SessionRepository(session)

        # TODO - Get the project object
        project = prorep.get_by_name(args.project)

        # TODO - Check that there is an open session for the project
        if not sesrep.is_there_open_session(project.project_id):
            print(f"Error: There is no open session for project {args.project}.")
            return

        # Get the open session for the project
        sesh = sesrep.get_open_session(project.project_id)

        # TODO - End the open session for the project
        sesrep.close_session(sesh.session_id, notes=args.message)


def cmd_print(args):
    print(f"Showing history for project: {args.project}")

    with get_session() as session:
        prorep = ProjectRepository(session)
        sesrep = SessionRepository(session)

        # TODO - Get the project object
        project = prorep.get_by_name(args.project)

        sessions = sesrep.get_all_sessions(project.project_id)
        for sesh in sessions:
            id = sesh.session_id
            start = sesh.session_start_time
            end = sesh.session_end_time
            duration = sesh.session_duration
            notes = sesh.session_notes
            print(
                f"Session ID: {id}, Duration: {duration}, Start: {start}, End: {end}, Notes: {notes}"
            )


def main():
    parser = argparse.ArgumentParser(prog="timetrack")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # --- begin ---
    p_begin = subparsers.add_parser("begin", help="Start tracking a project")
    p_begin.add_argument("-p", "--project", required=True, help="Project name")
    p_begin.set_defaults(func=cmd_begin)

    # --- end ---
    p_end = subparsers.add_parser("end", help="Stop tracking a project")
    p_end.add_argument("-p", "--project", required=True, help="Project name")
    p_end.add_argument("-m", "--message", help="Session note")
    p_end.set_defaults(func=cmd_end)

    # --- print ---
    p_print = subparsers.add_parser("print", help="Print project history")
    p_print.add_argument("-p", "--project", required=True, help="Project name")
    p_print.set_defaults(func=cmd_print)

    args = parser.parse_args()
    args.func(args)  # calls whichever cmd_* function matches the subcommand


if __name__ == "__main__":
    main()

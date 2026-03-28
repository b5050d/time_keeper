# Initial Architecture Ideas:
- This app should be able to be run locally
- Ideally this app would backup to something on the cloud, but I am not sure that I want to have to do this quite yet
- This application could potentially be just a command line tool

## Command Line Tool conception:
### User Starts working on a project:
> timetrack begin -p project1
- Should only allow a new sesh to be created if the last one is closed (across all projects)

### User stops working on a project:
> timetrack end -p project1 -m "Worked on adding blah blah blah to the project"
- Should look for any open seshes for that project, if there is no open sesh for that project, it should fail 

### User requests the session data worked for a project
> timetrack print -p project1

^ The above would literally just print out for each session, the start time, the stop time, total time worked, and the comment, with some formatting for readability


## Ok, moving to a web based solution that I can run on my raspberry pi and access on my home network or from elsewhere if I want to
- Simple Flask app (dont even need threads)
- Simple Sqlite3 DB stored locally on RPi
- Endpoint Ideas:
    - Projects view (view all projects that I have)
    - Project View (view and visualize sessions over time)
    - Start and Stop a session...
        - A single endpoint
        - A drop down for a project
        - A big start button
        - A 
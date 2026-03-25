from pathlib import Path

from clawteam.spawn.sessions import SessionStore
from clawteam.team.mailbox import MailboxManager
from clawteam.team.manager import TeamManager
from clawteam.team.tasks import TaskStore
from clawteam.workspace.manager import WorkspaceManager

team_name = "research-demo"

team = TeamManager.get_team(team_name)
print("Team config:")
print(team.model_dump() if team else "team not found")

tasks = TaskStore(team_name)
print("\nTasks:")
for task in tasks.list_tasks():
    print(task.id, task.owner, task.status, task.subject)

mailbox = MailboxManager(team_name)
print("\nRecent events:")
for event in mailbox.get_event_log(limit=5):
    print(event.timestamp, event.type, event.from_agent, "->", event.to)

sessions = SessionStore(team_name)
print("\nSaved sessions:")
for session in sessions.list_sessions():
    print(session.agent_name, session.session_id, session.last_task_id)

workspace_manager = WorkspaceManager.try_create(Path.cwd())
if workspace_manager:
    print("\nWorkspaces:")
    for workspace in workspace_manager.list_workspaces(team_name):
        print(workspace.agent_name, workspace.branch_name, workspace.worktree_path)
else:
    print("\nNo git repo detected, so no worktree manager was created.")

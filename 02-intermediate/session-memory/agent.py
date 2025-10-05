"""
Exercise 5: Session & Memory Management - Personal Assistant
Demonstrates stateful conversations with session, user, app, and temp state scopes.
"""

from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext


# Tools that demonstrate different state scopes

def save_user_preference(key: str, value: str, tool_context: ToolContext) -> dict:
    """Save a user preference that persists across all sessions.

    Args:
        key: Preference key (e.g., 'timezone', 'language', 'notification_style')
        value: Preference value

    Returns:
        Confirmation with saved preference
    """
    # user: prefix = persists across sessions for this user
    tool_context.state[f'user:{key}'] = value

    return {
        "status": "saved",
        "message": f"Saved preference: {key} = {value}",
        "scope": "user (persists across sessions)"
    }


def get_user_preference(key: str, tool_context: ToolContext) -> dict:
    """Get a saved user preference.

    Args:
        key: Preference key to retrieve

    Returns:
        The preference value or not found message
    """
    value = tool_context.state.get(f'user:{key}')

    if value:
        return {
            "status": "found",
            "key": key,
            "value": value
        }
    else:
        return {
            "status": "not_found",
            "message": f"No preference found for: {key}"
        }


def add_todo(task: str, tool_context: ToolContext) -> dict:
    """Add a task to the user's todo list.

    Args:
        task: The task description

    Returns:
        Updated todo list
    """
    # Get current todo list (user scope - persists across sessions)
    todos = tool_context.state.get('user:todos', [])

    # Add new task
    todos.append({
        "task": task,
        "completed": False,
        "added_at": "now"  # In production, use actual timestamp
    })

    # Save back to user state
    tool_context.state['user:todos'] = todos

    return {
        "status": "added",
        "task": task,
        "total_todos": len(todos),
        "todos": todos
    }


def list_todos(tool_context: ToolContext) -> dict:
    """List all todos for the user.

    Returns:
        List of all todos
    """
    todos = tool_context.state.get('user:todos', [])

    if not todos:
        return {
            "status": "empty",
            "message": "No todos found. Add some tasks!"
        }

    return {
        "status": "success",
        "total": len(todos),
        "todos": todos
    }


def complete_todo(task_index: int, tool_context: ToolContext) -> dict:
    """Mark a todo as completed.

    Args:
        task_index: Index of the task (0-based)

    Returns:
        Updated status
    """
    todos = tool_context.state.get('user:todos', [])

    if not todos:
        return {"status": "error", "message": "No todos found"}

    if task_index < 0 or task_index >= len(todos):
        return {
            "status": "error",
            "message": f"Invalid index. You have {len(todos)} todos (0-{len(todos)-1})"
        }

    todos[task_index]["completed"] = True
    tool_context.state['user:todos'] = todos

    return {
        "status": "completed",
        "task": todos[task_index]["task"],
        "remaining": sum(1 for t in todos if not t["completed"])
    }


def set_conversation_context(context: str, tool_context: ToolContext) -> dict:
    """Set context for current conversation (session scope only).

    Args:
        context: The context to remember for this conversation

    Returns:
        Confirmation
    """
    # No prefix = session scope (current conversation only)
    tool_context.state['conversation_context'] = context

    return {
        "status": "set",
        "context": context,
        "scope": "session (current conversation only)"
    }


def get_app_info(tool_context: ToolContext) -> dict:
    """Get application-wide information (shared by all users).

    Returns:
        App information
    """
    # app: prefix = global for all users
    version = tool_context.state.get('app:version', '1.0.0')
    status = tool_context.state.get('app:status', 'operational')
    announcement = tool_context.state.get('app:announcement', 'No announcements')

    return {
        "version": version,
        "status": status,
        "announcement": announcement,
        "scope": "application (shared by all users)"
    }


# Create the personal assistant agent

root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name="PersonalAssistant",
    instruction="""You are a helpful personal assistant with memory and context awareness.

    You can help users with:
    1. **Preferences** - Save and recall user preferences across sessions
       - Use save_user_preference to remember things like timezone, language, notification style
       - Use get_user_preference to recall saved preferences

    2. **Todo List** - Manage the user's task list (persists across sessions)
       - Use add_todo to add new tasks
       - Use list_todos to show all tasks
       - Use complete_todo to mark tasks done

    3. **Conversation Context** - Track context within current conversation
       - Use set_conversation_context for session-specific information

    4. **App Information** - Provide app-wide information
       - Use get_app_info to show version, status, announcements

    **Key Behaviors:**
    - When user introduces themselves, remember their name with save_user_preference
    - When user mentions preferences, save them for future sessions
    - Proactively use saved preferences to personalize responses
    - Check context from previous turns in the current conversation
    - Be friendly and remember what users tell you

    **State Scopes You Use:**
    - `user:*` - User preferences and todos (persist across ALL sessions)
    - `conversation_context` - Current conversation only
    - `app:*` - Application-wide info (all users)

    Be helpful, personalized, and context-aware!""",
    tools=[
        save_user_preference,
        get_user_preference,
        add_todo,
        list_todos,
        complete_todo,
        set_conversation_context,
        get_app_info
    ]
)


# Set some app-wide state (in production, this would be set by admin)
# Note: This is for demonstration - in real use, you'd set this elsewhere
def initialize_app_state():
    """Initialize application-wide state (demo only)."""
    print("Note: In production, app-wide state would be set by administrators")
    print("For this demo, we're simulating app state with these values:")
    print("  app:version = '1.0.0'")
    print("  app:status = 'operational'")
    print("  app:announcement = 'Welcome to Personal Assistant v1.0!'")


if __name__ == "__main__":
    print("=== Personal Assistant with Session & Memory ===\n")
    print("This agent demonstrates stateful conversations with different scopes:\n")
    print("📝 State Scopes:")
    print("  • user: prefix    → Persists across ALL sessions for the user")
    print("  • (no prefix)     → Current session only")
    print("  • app: prefix     → Global for ALL users")
    print("  • temp: prefix    → Discarded after each turn\n")

    initialize_app_state()

    print("\nTry running with: adk web")
    print("\nThen select 'session-memory' and try:")
    print("  • 'My name is Alice' (saves to user:name)")
    print("  • 'Add a todo: Buy groceries' (saves to user:todos)")
    print("  • 'What's my name?' (recalls from user:name)")
    print("  • 'List my todos' (recalls from user:todos)")
    print("  • 'Set timezone preference to EST'")
    print("  • 'What are my preferences?'")
    print("\n💡 Close and reopen adk web, ask 'What's my name?' - it remembers!")

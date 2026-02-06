# DevTeam Architecture

## Overview
This is a multi-agent Next.js development system built with LangGraph. The system uses three specialized agents that work in sequence to plan, manage, and execute Next.js development tasks.

## Agent Flow Architecture

```mermaid
graph TD
    START([START]) --> PLAN[Planning Agent]
    PLAN --> MANAGER[Manager Agent]
    MANAGER --> |Check Tasks| DECISION1{Tasks Complete?}
    DECISION1 --> |No| DEV[Developer Agent]
    DECISION1 --> |Yes| END1([END])
    DEV --> DECISION2{Tool Calls?}
    DECISION2 --> |Yes| TOOLS[MCP Tools]
    DECISION2 --> |No| END2([END])
    TOOLS --> DEV
```

## Agent Details

### 1. Planning Agent (PLAN)
- **Model**: Qwen 3
- **Purpose**: Strategic planning and architecture design
- **Input**: User request/requirements
- **Output**: High-level Next.js development plan
- **Responsibilities**:
  - Analyze user requirements
  - Design Next.js architecture (App Router, components, routes)
  - Identify major implementation phases
  - Consider Next.js best practices

### 2. Manager Agent (MANAGER)
- **Model**: Qwen 3
- **Purpose**: Task breakdown and project management
- **Input**: Plan from Planning Agent
- **Output**: Detailed, actionable development tasks
- **Responsibilities**:
  - Break down plan into specific tasks
  - Prioritize tasks by dependencies
  - Provide Next.js-specific technical guidance
  - Decide if tasks are complete or need developer execution
- **Flow Control**: 
  - If tasks complete → END
  - If tasks need execution → Developer Agent

### 3. Developer Agent (DEV)
- **Model**: Qwen 3 Coder (30B)
- **Purpose**: Code implementation and file manipulation
- **Input**: Task from Manager Agent
- **Output**: Implemented code changes
- **Tools**: MCP Filesystem tools
- **Responsibilities**:
  - Read and understand existing code
  - Implement Next.js components and features
  - Create/modify TypeScript files
  - Follow Next.js conventions (Server Components, App Router, etc.)
  - Use proper TypeScript types and Tailwind CSS
- **Flow Control**:
  - If tool calls needed → MCP Tools → back to Developer
  - If task complete → END

## MCP Tools Integration

### Available Tools
The Developer Agent has access to filesystem tools via MCP (Model Context Protocol):
- `read_file`: Read file contents
- `write_file`: Create or overwrite files
- `edit_file`: Modify existing files
- `list_directory`: Browse directory structure
- `search_files`: Search for patterns in code

### Tool Execution Flow
1. Developer decides to use a tool
2. Tool call is executed via ToolNode
3. Tool result is returned to Developer
4. Developer processes result and continues or finishes

## State Management

### AgentState
```python
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
```
- Messages accumulate through the pipeline
- Each agent adds its output to the message history
- Enables context preservation across agents

## Workspace Structure

```
DevTeam/
├── agents/
│   ├── graph.py         # LangGraph workflow definition
│   ├── prompt.py        # System prompts for each agent
│   ├── config.py        # LLM configuration
│   └── mcp_client.py    # MCP tools integration
├── workspace/
│   └── source-code/     # Next.js project directory
│       └── app/         # Next.js App Router
└── main.py              # Entry point
```

## Next.js Focus

All agents are specialized for Next.js development:
- **App Router** architecture
- **Server Components** by default
- **TypeScript** with proper typing
- **Tailwind CSS** for styling
- File conventions: `page.tsx`, `layout.tsx`, `route.ts`, etc.

## Key Features

1. **Autonomous Development**: Developer agent can execute tasks independently with filesystem access
2. **Multi-Stage Planning**: Separate planning and management phases ensure thorough analysis
3. **Tool Loop**: Developer can make multiple tool calls until task completion
4. **Context Preservation**: State flows through all agents maintaining full context
5. **Conditional Routing**: Smart decisions about when to continue or terminate

## Usage Flow

1. User provides a Next.js development request
2. Planning Agent creates strategic plan
3. Manager Agent breaks down into tasks
4. Developer Agent implements changes using tools
5. System completes when all tasks are done

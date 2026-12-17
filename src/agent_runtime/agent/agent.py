
from agent_runtime.agent.tools import AgentTool 


class Agent:

    def __init__(self, name: str, tools: list[AgentTool] | None = None ):

        self.name = name
        self.tools = tools

    async def run(self):
        print('running ', self.name)

        print('will now execute all my tools')
        for tool in self.tools:
            print(f'Executing tool {tool.tool_name}')
            await tool.execute()


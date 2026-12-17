

class AgentTool: 

    def __init__(self, tool_name:str):

        self.tool_name = tool_name 


    async def execute(self):
        print(f'executing {self.tool_name}')

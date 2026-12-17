from agent_runtime.agent.tools import AgentTool
import asyncio 

class HumanApprovalTool(AgentTool):
    
    def __init__(self, tool_name: str):
        super().__init__(tool_name)


    async def _request_approval(self) -> bool:
        
        approved = False

        print('We will pause this event loop because executing this tool requires your approval.') 
        while True: 
            user_answer = await asyncio.to_thread(input, 'Please answer yes / no whether we may proceed with execution\n')
            stripped_answer = user_answer.strip().lower() 
            if stripped_answer == 'yes' or stripped_answer == 'no':
                approved = (stripped_answer == 'yes')
                break 
            print('Please answer either yes, or no. We will not continue otherwise') 
        return approved

    async def execute(self):
       get_approval_task = asyncio.create_task(self._request_approval())

       approved = await get_approval_task 

       if approved: 
            print('Recieved approval, running tool!') 
       else:
            print('Not approved, exiting') 



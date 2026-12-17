

import asyncio

from agent_runtime.agent.agent import Agent
from agent_runtime.agent.human_approval_tool import HumanApprovalTool

async def run_message() -> None: 
   

    my_agent = Agent('bob', [HumanApprovalTool('bob approval tool')])

    while True: 

        print('Hello user, please enter in some input: ')

        message = await asyncio.to_thread(input)

        print('recieved ', message)
        
        await my_agent.run()

        print('Finished running on input ', message)
        




def main() -> None:
   

    asyncio.run(run_message())



    

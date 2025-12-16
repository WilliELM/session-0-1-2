# AIProjectClient: A simplified version of Azure AI Foundry
# This shows how classes, constructors, and methods work together
# Similar to the real project_client you'll use in Session 3

# %%
# Simplified AIProjectClient
class AIProjectClient:
    def __init__(self, endpoint, model):
        self.endpoint = endpoint
        self.model = model
        self.agents = []        # List to store agents
        print(f"Connected to: {endpoint}")
    
    def create_agent(self, name, instructions):
        # Create an agent dictionary
        agent = {
            "id": f"agent_{len(self.agents) + 1}",
            "name": name,
            "model": self.model,
            "instructions": instructions
        }
        self.agents.append(agent)
        print(f"Created: {agent['id']}")
        return agent
    
    def list_agents(self):
        print(f"\nAgents ({len(self.agents)}):")
        for agent in self.agents:
            print(f"  {agent['id']}: {agent['name']}")
    
    def delete_agent(self, agent_id):
        self.agents = [a for a in self.agents if a["id"] != agent_id]
        print(f"Deleted: {agent_id}")

# %%
# Using the client - like in Azure AI Foundry
client = AIProjectClient("https://my-project.com", "gpt-4")

# Create agents
agent1 = client.create_agent("Helper", "You are helpful")
agent2 = client.create_agent("Writer", "You write well")

# List all agents
client.list_agents()

# Delete an agent
client.delete_agent("agent_1")

# List again
client.list_agents()
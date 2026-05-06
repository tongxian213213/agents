from typing import List, Dict, Any

class BaseAgent:
    def __init__(self, name: str):
        self.name = name

    def run(self, task: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError


class PlannerAgent(BaseAgent):
    def run(self, task):
        print(f"[{self.name}] Planning task...")
        subtasks = [
            {"type": "code", "content": task["input"]},
            {"type": "execute"},
            {"type": "evaluate"}
        ]
        return {"subtasks": subtasks}


class ExecutorAgent(BaseAgent):
    def run(self, task):
        print(f"[{self.name}] Running task: {task['type']}")

        if task["type"] == "code":
            code = f"print('Processing: {task['content']}')"
            return {"type": "code", "result": code}

        elif task["type"] == "execute":
            return {"type": "execute", "result": "execution_success"}

        elif task["type"] == "evaluate":
            return {"type": "evaluate", "result": "ok"}

        return {"type": task["type"], "result": None}


class CriticAgent(BaseAgent):
    def run(self, results):
        print(f"[{self.name}] Evaluating results...")
        for r in results:
            if r["result"] is None or "error" in str(r["result"]).lower():
                return {"status": "fail"}
        return {"status": "success"}


class MultiAgentSystem:
    def __init__(self):
        self.planner = PlannerAgent("Planner")
        self.executor = ExecutorAgent("Executor")
        self.critic = CriticAgent("Critic")

    def run(self, user_input: str, max_retry=2):
        attempt = 0

        while attempt <= max_retry:
            print(f"\n=== Attempt {attempt + 1} ===")
            task = {"input": user_input}

            plan = self.planner.run(task)
            subtasks = plan["subtasks"]

            results = []

            for sub in subtasks:
                result = self.executor.run(sub)
                results.append(result)

            evaluation = self.critic.run(results)

            if evaluation["status"] == "success":
                print("[System] Task completed successfully")
                return results

            print("[System] Task failed, retrying...")
            attempt += 1

        print("[System] Max retries reached")
        return results


if __name__ == "__main__":
    system = MultiAgentSystem()
    output = system.run("analyze data and generate report")
    print("\nFinal Output:", output)

from backend.agents.intake_agent import IntakeAgent
from backend.agents.worker_agent import WorkerAgent
from backend.agents.verifier_agent import VerifierAgent
from backend.agents.approval_agent import ApprovalAgent
from backend.agents.exception_agent import ExceptionAgent
from backend.agents.replay_agent import ReplayAgent


class AgentRouter:

    def __init__(self):

        self.intake = IntakeAgent()

        self.worker = WorkerAgent()

        self.verifier = VerifierAgent()

        self.approval = ApprovalAgent()

        self.exception = ExceptionAgent()

        self.replay = ReplayAgent()

    def get_agent(

        self,

        agent_name,

    ):

        agent_name = agent_name.lower()

        if agent_name == "intake":

            return self.intake

        if agent_name == "worker":

            return self.worker

        if agent_name == "verifier":

            return self.verifier

        if agent_name == "approval":

            return self.approval

        if agent_name == "exception":

            return self.exception

        if agent_name == "replay":

            return self.replay

        raise ValueError(f"Unknown Agent : {agent_name}")
    def execute(

        self,

        agent_name,

        **kwargs

    ):

        agent = self.get_agent(

            agent_name

        )

        if agent_name == "intake":

            return agent.run(

                pdf_file=kwargs.get("pdf_file"),

                email_file=kwargs.get("email_file"),

                json_file=kwargs.get("json_file"),

            )

        elif agent_name == "worker":

            return agent.process(

                kwargs.get("contract")

            )

        elif agent_name == "verifier":

            return agent.verify(

                kwargs.get("contract"),

                kwargs.get("worker_result"),

            )

        elif agent_name == "approval":

            return agent.approve(

                kwargs.get("contract"),

                kwargs.get("verifier_result"),

            )

        elif agent_name == "exception":

            return agent.handle(

                kwargs.get("contract_id"),

                kwargs.get("reason"),

                kwargs.get("details"),

            )

        elif agent_name == "replay":

            return agent.replay(

                kwargs.get("contract_id")

            )

        raise ValueError("Unsupported agent.")
    def close(self):

        self.intake.close()

        self.worker.close()

        self.verifier.close()

        self.approval.close()

        self.exception.close()

        self.replay.close()


if __name__ == "__main__":

    router = AgentRouter()

    print(router.get_agent("worker"))

    router.close()
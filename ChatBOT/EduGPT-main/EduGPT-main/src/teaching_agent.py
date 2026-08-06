from typing import List


class TeachingGPT:
    """A lightweight teaching agent that works fully offline."""

    def __init__(self) -> None:
        self.syllabus: str = ""
        self.conversation_topic: str = ""
        self.conversation_history: List[str] = []

    def seed_agent(self, syllabus, task):
        self.syllabus = syllabus
        self.conversation_topic = task
        self.conversation_history = []

    def human_step(self, human_input):
        self.conversation_history.append(f"User: {human_input}")

    def instructor_step(self) -> str:
        if not self.syllabus:
            return "Please build a syllabus first by entering a topic."

        user_turns = sum(1 for item in self.conversation_history if item.startswith("User:"))
        if user_turns <= 1:
            return (
                f"Welcome! I will guide you through {self.conversation_topic or 'this topic'} step by step.\n\n"
                "Start with the basics, then move to practical examples and review what you learned."
            )

        overview = self.syllabus.splitlines()[0] if self.syllabus.splitlines() else "Lesson"
        return (
            f"Continuing from the syllabus: {overview}\n\n"
            "Here is the next part of the lesson: explain the main idea, give a simple example, and then ask the learner to try a short exercise."
        )


teaching_agent = TeachingGPT()

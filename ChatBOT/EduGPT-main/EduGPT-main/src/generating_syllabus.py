from typing import List


def _clean_topic(topic: str) -> str:
    cleaned = " ".join((topic or "").split()).strip()
    return cleaned or "the requested topic"


def generate_syllabus(topic, task) -> str:
    topic_name = _clean_topic(topic)
    task_summary = (task or f"teach {topic_name}").strip()

    return (
        f"Course Syllabus: {topic_name}\n\n"
        f"Goal: {task_summary}\n\n"
        "1. Introduction\n"
        f"   - What {topic_name} is and why it matters\n"
        "   - Key terminology and learning objectives\n"
        "2. Core Concepts\n"
        "   - Fundamental ideas and definitions\n"
        "   - Common patterns, tools, or frameworks\n"
        "3. Hands-On Practice\n"
        "   - Guided examples and exercises\n"
        "   - Troubleshooting common mistakes\n"
        "4. Review and Next Steps\n"
        "   - Summary of the key takeaways\n"
        "   - Suggested follow-up topics for deeper study"
    )

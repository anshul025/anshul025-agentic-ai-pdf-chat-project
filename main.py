# from agents.planner_agent import plan_task

# if __name__ == "__main__":
#     task = input("Enter your task: ")
#     steps = plan_task(task)

#     print("\nGenerated Plan:")
#     print(steps)


# from memory.vector_store import create_vector_store
# from tools.memory_tool import split_text

# if __name__ == "__main__":
#     sample_text = """
#     Agentic AI systems can plan tasks, store memory,
#     and use tools autonomously to solve complex problems.
#     """

#     chunks = split_text(sample_text)
#     vectorstore = create_vector_store(chunks)

#     docs = vectorstore.similarity_search("What is Agentic AI?")
#     print(docs[0].page_content)

# from memory.vector_store import create_vector_store
# from tools.memory_tool import split_text
# from agents.qa_agent import answer_question

# if __name__ == "__main__":
#     text = """
#     Agentic AI systems can plan tasks, store memory,
#     and use tools autonomously to solve complex problems.
#     They are commonly used in autonomous research,
#     document analysis, and decision support systems.
#     """

#     chunks = split_text(text)
#     vectorstore = create_vector_store(chunks)

#     question = input("Ask a question: ")
#     answer = answer_question(vectorstore, question)

#     print("\nAnswer:")
#     print(answer)

from tools.pdf_tool import read_pdf
from tools.memory_tool import split_text
from memory.vector_store import create_vector_store
from agents.qa_agent import answer_question

if __name__ == "__main__":
    pdf_path = input("Enter PDF path: ")
    pdf_text = read_pdf(pdf_path)

    chunks = split_text(pdf_text)
    vectorstore = create_vector_store(chunks)

    while True:
        question = input("\nAsk a question (or type exit): ")
        if question.lower() == "exit":
            break

        answer = answer_question(vectorstore, question)
        print("\nAnswer:")
        print(answer)

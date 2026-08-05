from core.agent_manager import AgentManager


def main():

    print("=" * 60)
    print("PODCAST AI")
    print("=" * 60)

    topic = input("\n¿Qué tema quieres investigar?\n\n> ")

    manager = AgentManager()

    research, verification = manager.research_and_verify(topic)

    print("\n" + "=" * 60)
    print("INFORME DEL INVESTIGADOR")
    print("=" * 60)
    print(research.summary)

    print("\n" + "=" * 60)
    print("INFORME DEL VERIFICADOR")
    print("=" * 60)
    print(verification)


if __name__ == "__main__":
    main()
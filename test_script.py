from agents.orchestrator_agent import OrchestratorAgent


def main():

    print("=" * 60)
    print("PODCAST AI")
    print("=" * 60)

    orchestrator = OrchestratorAgent()

    script = orchestrator.generate_podcast()

    print("\n" + "=" * 60)
    print("GUION DEL PODCAST")
    print("=" * 60)

    print(script)


if __name__ == "__main__":
    main()
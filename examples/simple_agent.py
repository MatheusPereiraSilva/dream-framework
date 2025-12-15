from dream import Memory
from dream.backends.inmemory import InMemoryBackend

def main():
    backend = InMemoryBackend()
    memory = Memory(backend=backend)

    memory.ingest(
        "User prefers narrative gameplay and dislikes long combat",
        {"user_id": "123"}
    )

    memory.ingest(
        "User likes dark fantasy settings",
        {"user_id": "123"}
    )

    results = memory.retrieve("combat")

    print("Retrieved memories:")
    for r in results:
        print("-", r["content"])

if __name__ == "__main__":
    main()

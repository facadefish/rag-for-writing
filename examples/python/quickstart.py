from sdk.python.client import RagWritingClient


def main() -> None:
    client = RagWritingClient("http://localhost:8000")
    result = client.health()
    print("Gateway health:", result)


if __name__ == "__main__":
    main()

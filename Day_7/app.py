
import uuid

from langgraph.types import Command
from graph import graph


def run():

    print("=" * 60)
    print("          CATERING AI AGENT")
    print("=" * 60)

    print("Welcome! Enter your catering requirements.")
    print("Type 'quit' to exit.\n")

    while True:

        msg = input("Customer: ").strip()

        if msg.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        config = {
            "configurable": {
                "thread_id": str(uuid.uuid4())
            }
        }

        try:

            result = graph.invoke(
                {"message": msg},
                config
            )

            if "__interrupt__" in result:

                payload = result["__interrupt__"][0].value
                order = payload["order"]

                print("\n" + "=" * 60)
                print("          OWNER APPROVAL REQUIRED")
                print("=" * 60)

                print(f"Customer       : {order['name']}")
                print(f"Phone          : {order['phone']}")
                print(f"Event          : {order['event_type']}")
                print(f"Event date     : {order['event_date']}")
                print(f"Guests         : {order['guest_count']}")
                print(f"Food type      : {order['food_type']}")
                print(f"Menu items     : {', '.join(order['menu_items'])}")
                print(f"Service type   : {order['service_type']}")
                print(f"Venue          : {order['venue']}")
                print(f"Unit price     : Rs {order['unit_price']}")
                print(f"Total          : Rs {order['total']:.2f}")
                print(f"Notes          : {order['notes']}")

                print("=" * 60)

                while True:

                    answer = input(
                        "Approve booking? (yes/no): "
                    ).strip().lower()

                    if answer in ("yes", "y", "no", "n"):
                        break

                    print("Please enter yes or no.")

                result = graph.invoke(
                    Command(resume=answer),
                    config
                )

            print(f"\nCatering Agent: {result['reply']}\n")

        except Exception as exc:

            print("\nCatering Agent: Could not process your booking.")
            print(f"Error: {exc}\n")


if __name__ == "__main__":
    run()

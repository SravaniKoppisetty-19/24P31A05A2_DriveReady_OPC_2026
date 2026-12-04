import uuid

from langgraph.types import Command
from graph import graph


while True:

    message = input(
        "\nCustomer (or 'quit'): "
    ).strip()

    if message.lower() == "quit":
        break

    # One conversation thread for this order.
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        result = graph.invoke(
            {
                "message": message
            },
            config
        )

        # Check whether the graph paused for owner approval.
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print("\n========== OWNER APPROVAL ==========")

            print(
                f"Customer : {order['name']}"
            )

            print(
                f"Plant    : {order['item']}"
            )

            print(
                f"Quantity : {order['qty']}"
            )

            print(
                f"Pickup   : {order['date']}"
            )

            print(
                f"Total    : Rs {order['total']}"
            )

            print("====================================")

            answer = input(
                "Approve this order? (yes/no): "
            ).strip()

            # Resume the same paused graph using the same config.
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBot:", result["reply"])

    except Exception as error:

        print(
            "Bot: Sorry, I couldn't read that order. "
            "Please send your name, plant, quantity and pickup date."
        )

        print("Error:", error)

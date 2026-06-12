class A2ARouter:

    def send_message(self, message):

        print("\n===================================")
        print("[A2A ROUTER] Routing Message")
        print("===================================")

        print(f"FROM: {message.sender}")
        print(f"TO: {message.receiver}")
        print(f"TASK: {message.task}")

        return message
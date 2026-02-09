def initialize_chat():
    """
    Initializes the chat by getting user input, connecting to the network,
    joining a group, and returning the chat channel.
    """
    # 1. Get the user's username
    username = get_username()

    # 2. Get the desired chat group to join
    group_name = get_chat_group()

    # 3. Connect as a peer node
    # Assuming this returns a network handler object
    network_node = connect_to_network()

    # 4. Joins the group
    # Assuming this requires the network_node, username, and group_name
    join_group(network_node, username, group_name)

    # 5. Return a chat channel (or reference to the joined group)
    chat_channel = f"{group_name}@{network_node}"
    return chat_channel

import zmq

def test_initialize_chat():
    try:
        channel = initialize_chat()
        # Verify the type matches zmq.sugar.socket.Socket
        assert type(channel) == zmq.sugar.socket.Socket, "Should return a ZMQ Socket"
        print(f"Initialization successful: {type(channel)}")
    except Exception as e:
        print(f"Initialization failed: {e}")

test_initialize_chat()

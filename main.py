def get_username():
    """
    Asks user for a username, removes trailing/leading whitespace,
    and returns it in uppercase.
    """
    # 1. Ask for input
    raw_username = input("Enter your username: ")

    # 2. Remove whitespace (strip) and 3. Convert to upper case
    processed_username = raw_username.strip().upper()

    # 4. Return the result
    return processed_username

# Example of how to call the function:
# username = get_username()
# print("Processed username:", username)

def get_group():
    """Asks user for a group name, strips whitespace, and returns uppercase."""
    # 1. Ask for user input
    group_name = input("Enter the group name you'd like to join: ")

    # 2. Remove forward/trailing whitespace (.strip()) and convert to upper case (.upper())
    processed_group = group_name.strip().upper()

    # 3. Return the result
    return processed_group

# Example usage:
# new_group = get_group()
# print(f"Joining group: {new_group}")

# Assuming these are implemented functions
def test_getters():
    # Example: If get_username() prompts for input,
    # mock the input to 'Alice'
    assert get_username() == 'Alice', "Username should be Alice"
    assert get_group() == 'General', "Group should be General"
    assert get_message() == 'Hello', "Message should be Hello"
    print("Getters tested successfully.")

test_getters()

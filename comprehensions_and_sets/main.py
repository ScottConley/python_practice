"""02 - Comprehensions and Sets"""

# Prompt: Given a list of server user sessions write a script that produces...
# active_users: a set of unique usernames where active is true
# user_roles: a dictionary mapping each unique username to their role
# has_active_roles: a boolean checking if at least one session is both admin and active

sessions = [
    ("scott", "admin", True),
    ("alex", "editor", True),
    ("scott", "admin", False),
    ("maria", "viewer", True),
    ("alex", "editor", True),
    ("guest", "viewer", False),
]


def active_users_loop(sessions):
    inactive_users, active_users = [], []

    for name, role, active in sessions:
        if active == True and name not in active_users:
            active_users.append(name)
        if active == False and name not in inactive_users:
            inactive_users.append(name)

    return inactive_users, active_users


def active_users_set_comprehension(sessions):

    # This is set comprehension - like list comprehension but you ignore duplicates!
    active_users = {name for name, role, active in sessions if active}
    return active_users


def never_active_users(sessions):
    # In python, use _ if you need to unpack a variable but don't plan to use it

    active_users = {name for name, _, active in sessions if active}
    all_users = {name for name, _, _ in sessions}

    # Remember that you can "do math" with sets!
    never_active = all_users - active_users

    return never_active


def user_roles_loop(sessions):
    user_roles = {}

    # This loop handles if a user has multiple roles
    # Try it out by changing scott or alex to have two different roles
    for name, _, _ in sessions:
        user_roles[name] = {role for n, role, _ in sessions if n == name}

    # The second part of this return is an example dictionary comprehension
    # It won't handle multiple roles like the above loop will, however...
    return user_roles, {name: role for name, role, _ in sessions}


def has_active_admin(sessions):
    # any() allows you to pass in a boolean expression to returns true
    # if the boolean is true for the list/dictionary/set/etc... you run it on
    return any(role == "admin" and active for _, role, active in sessions)


def main():

    funcs = [
        active_users_loop,
        active_users_set_comprehension,
        never_active_users,
        user_roles_loop,
        has_active_admin,
    ]

    for func in funcs:
        print(f"{func.__name__}: {func(sessions)}\n")


if __name__ == "__main__":
    main()

def get_mfa_gaps(users):
    gaps = []

    for user in users:
        if not user["mfa"]:
            gaps.append(user)

    return gaps


def get_admin_gaps(users):
    gaps = []

    for user in users:
        if not user["mfa"] and user["is_admin"]:
            gaps.append(user)

    return gaps
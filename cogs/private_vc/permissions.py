import discord


def get_default_role_overwrite() -> discord.PermissionOverwrite:
    """通常作成時のデフォルトロール（@everyone）用パーミッション（表示あり・参加可）"""
    return discord.PermissionOverwrite(
        view_channel=True,
        connect=True,
        manage_channels=False,
        mute_members=False,
        deafen_members=False,
        move_members=False,
    )


def get_locked_role_overwrite() -> discord.PermissionOverwrite:
    """鍵付き作成時のデフォルトロール（@everyone）用パーミッション（表示あり・接続禁止）"""
    return discord.PermissionOverwrite(
        view_channel=True,
        connect=False,
        manage_channels=False,
        mute_members=False,
        deafen_members=False,
        move_members=False,
    )


def get_hidden_role_overwrite() -> discord.PermissionOverwrite:
    """非表示作成時のデフォルトロール（@everyone）用パーミッション（非表示・接続禁止）"""
    return discord.PermissionOverwrite(
        view_channel=False,
        connect=False,
        manage_channels=False,
        mute_members=False,
        deafen_members=False,
        move_members=False,
    )


def get_owner_overwrite() -> discord.PermissionOverwrite:
    """オーナー用のパーミッション"""
    return discord.PermissionOverwrite(
        view_channel=True,
        connect=True,
        manage_channels=True,
        mute_members=True,
        deafen_members=True,
        move_members=True,
    )


def get_mod_overwrite() -> discord.PermissionOverwrite:
    """モデレーター用のパーミッション"""
    return discord.PermissionOverwrite(
        view_channel=True,
        connect=True,
        manage_channels=False,
        mute_members=True,
        deafen_members=True,
        move_members=True,
    )


def get_invite_overwrite() -> discord.PermissionOverwrite:
    """招待メンバー・ロール用のパーミッション"""
    return discord.PermissionOverwrite(
        view_channel=True,
        connect=True,
        manage_channels=False,
        mute_members=False,
        deafen_members=False,
        move_members=False,
    )


def get_default_overwrites(
    guild: discord.Guild,
    owner: discord.Member,
    mode: str = "normal",
) -> dict[discord.Role | discord.Member, discord.PermissionOverwrite]:
    """
    新規VC作成時の初期パーミッションを一括生成する
    mode:
      - "normal": 通常（表示あり・参加可）
      - "locked": 鍵付き（表示あり・接続禁止）
      - "hidden": 非表示（非表示・接続禁止）
    """
    if mode == "hidden":
        default_role_perm = get_hidden_role_overwrite()
    elif mode == "locked":
        default_role_perm = get_locked_role_overwrite()
    else:
        default_role_perm = get_default_role_overwrite()

    return {
        guild.default_role: default_role_perm,
        owner: get_owner_overwrite(),
    }
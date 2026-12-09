import minqlx


class original_client(minqlx.Plugin):

    def __init__(self):
        super().__init__()

        self.set_cvar_once(
            "qlx_originalClientOnly", "1"
        )

        self.add_hook(
            "player_connect",
            self.handle_player_connect,
            priority=minqlx.PRI_HIGHEST
        )

    def handle_player_connect(self, player):

        cvars = player.cvars

        if "ioql" not in cvars:
            return

        version = cvars.get("ioql", "unknown")

        self.logger.warning(
            "Alternative client detected: "
            "name=%r steam_id=%s version=%r",
            player.clean_name,
            player.steam_id,
            version
        )

        if self.get_cvar("qlx_originalClientOnly", bool):
            return (
                "Alternative clients are not allowed. "
                "Please use the original Steam Quake Live client."
            )

"""Classe Client de SoukConnect."""

import re


class Client:
    MOTIF_EMAIL = re.compile(
        r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$",
        re.IGNORECASE
    )

    def __init__(self, nom: str, email: str, ville: str, est_pro: bool = False):
        if not nom or not nom.strip():
            raise ValueError("Le nom du client est obligatoire.")

        if not self.MOTIF_EMAIL.match(email):
            raise ValueError(f"Adresse e-mail invalide : {email}")

        self._nom = nom.strip()
        self._email = email.lower()
        self._ville = ville
        self._est_pro = est_pro

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) -> str:
        return self._ville

    def est_pro(self) -> bool:
        return self._est_pro

    def __eq__(self, autre) -> bool:
        if not isinstance(autre, Client):
            return NotImplemented
        return self.email == autre.email

    def __hash__(self) -> int:
        return hash(self.email)

    def __repr__(self) -> str:
        return f"Client(nom={self.nom!r}, email={self.email!r})"

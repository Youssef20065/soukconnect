"""Gestion des codes promotionnels."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self):
        code_normalise = self.code.strip().upper()
        object.__setattr__(self, "code", code_normalise)

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être entre 1 et 50")

        if not re.fullmatch(r"[A-Z0-9]{4,20}", code_normalise):
            raise ValueError("Le code doit contenir 4 à 20 lettres majuscules ou chiffres")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Ce code promo est expiré")

        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Le montant minimum requis n'est pas atteint")

        return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))

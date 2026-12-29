import Mathlib.Tactic

namespace SharedDirections

/-- Equal sender restrictions for two parameters give equal correction
    profiles by applying coverage to the difference parameter. -/
theorem price {K V : Type} [Fintype K] [AddCommGroup K]
    (d : ℕ) (response : K →+ (Fin d → ZMod 2))
    (need : K → V → ZMod 2)
    (distinguishes : ∀ a, (∀ v, need a v = 0) → a = 0)
    (covers : ∀ a, response a = 0 → ∀ v, need a v = 0) :
    Fintype.card K ≤ 2 ^ d := by
  have inj : Function.Injective response := by
    intro a b h
    apply sub_eq_zero.mp
    apply distinguishes
    apply covers
    rw [map_sub, h, sub_self]
  have bound := Fintype.card_le_of_injective response inj
  simpa only [Fintype.card_fun, Fintype.card_fin, ZMod.card] using bound

#print axioms price
end SharedDirections

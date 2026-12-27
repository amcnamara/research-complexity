import Mathlib.Tactic.Abel
import Mathlib.Data.Finset.Card

namespace StarSignatures

open Finset

/-- If projection is injective on an affine space, it bounds the number
of allowed increments there. Only the injectivity implication is used. -/
theorem values {V W : Type} [DecidableEq W] (S : Finset V) (p : V → W)
    (T : Finset W) (sub : ∀ x ∈ S, p x ∈ T)
    (inj : Set.InjOn p (↑S : Set V)) (bound : T.card ≤ R) :
    S.card ≤ R :=
  (card_le_card_of_injOn p sub inj).trans bound

/-- Compare X and the chosen lower witness. m and n are the weights of
the two arms. p, q and r, s are weights before and after the two promotions
kept in reserve. All unchanged summands cancel. -/
theorem preserved {V : Type} [AddCommGroup V]
    (old u₀ v₀ link u v t₁ t₂ m n p q r s : V)
    (bridge : old - u₀ - v₀ = link - u - v)
    (first : r - p = t₁ - m - u)
    (second : s - q = t₂ - n - v) :
    old + t₁ + t₂ + p + q = u₀ + v₀ + link + m + n + r + s := by
  have hb : old = link - u - v + v₀ + u₀ :=
    (sub_eq_iff_eq_add).mp ((sub_eq_iff_eq_add).mp bridge)
  rw [hb, (sub_eq_iff_eq_add).mp first, (sub_eq_iff_eq_add).mp second]
  abel

/-- A reverse exchange, both fresh triples shortened, all but two
ordinary promotions undone. Track isolated, single and triple counts. -/
theorem counts (M z : ℕ) (h : 3 ≤ z) :
    (M + 2 + (z-3), M + 3 + 2 + (z-3), M+z+1-2-2-(z-3)) =
    (M+z-1, M+z+2, M) := by
  simp only [Prod.mk.injEq]
  omega

#print axioms values
#print axioms preserved
#print axioms counts
end StarSignatures

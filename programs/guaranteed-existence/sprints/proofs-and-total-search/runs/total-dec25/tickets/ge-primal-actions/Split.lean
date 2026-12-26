import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SingleAction
open Finset
variable {I R : Type*} [DecidableEq I] [CommRing R]

/-- The residual factor u is one for the row split, or a hit on the
    opposite row block for the recursion on mixed holes. -/
theorem firstHit (s : Finset I) (a b u : I → R) :
    ∏ i ∈ s, ((1 - a i * b i) * u i) =
    ∑ t ∈ s.powerset, (∏ i ∈ t, (1 - a i) * u i) *
      ∏ i ∈ s \ t, (a i * ((1 - b i) * u i)) := by
  rw [← prod_add (fun i => (1-a i)*u i) (fun i => a i*((1-b i)*u i))]
  exact prod_congr rfl fun i _ => by ring

/-- Empty rows and families of mixed holes use the same identity. -/
theorem someHit (s : Finset I) (x : I → R) :
    1 - ∏ i ∈ s, (1 - x i) =
    ∑ t ∈ s.powerset.erase ∅, (-1:R)^(t.card+1) * ∏ i ∈ t, x i := by
  rw [prod_sub (fun _ : I => (1:R)) x s,
    ← add_sum_erase _ _ (show ∅ ∈ s.powerset by simp)]
  simp only [card_empty, pow_zero, prod_const_one, prod_empty, mul_one,
    sub_add_eq_sub_sub, sub_self, zero_sub, ← Finset.sum_neg_distrib]
  simp [pow_succ, sum_neg_distrib]

/-- When no hole is mixed, A is unrestricted in t but required to
    hit those holes, B is excluded there and A is excluded elsewhere. -/
theorem noMixed (s : Finset I) (a b : I → R) :
    ∏ i ∈ s, (1 - (1 - a i)*(1 - b i)) =
    ∑ t ∈ s.powerset, (∏ i ∈ t, (1 - a i)*b i) * ∏ i ∈ s \ t, a i := by
  rw [← prod_add (fun i => (1-a i)*b i) a]
  exact prod_congr rfl fun i _ => by ring

/-- Choosing the smaller overloaded side rules out an expensive
    unbalanced split. The discarded side then fits its holes. -/
theorem discard {r₁ r₂ h₂ : ℕ}
    (choice : r₂ > h₂ → r₁ ≤ r₂)
    (big : r₁ + r₂ < 2 * r₁) : r₂ ≤ h₂ := by
  by_contra h
  have := choice (by omega)
  omega

#print axioms firstHit
#print axioms someHit
#print axioms noMixed
#print axioms discard
end SingleAction

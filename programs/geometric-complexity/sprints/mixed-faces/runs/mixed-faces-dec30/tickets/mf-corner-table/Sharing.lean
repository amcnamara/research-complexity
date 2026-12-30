import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CornerSharing
open Finset

/-- For one position, each eligible pair (test,label) maps to a test with
exactly that one winner hit. Each label acts by an involution.
The number of eligible pairs is bounded by the number of such tests. -/
theorem singleHit {Test Label : Type*}
    (pairs : Finset (Test × Label)) (single : Finset Test)
    (flip : Label → Test → Test) (hit : Test → Label → Prop)
    (inv : ∀ j t, flip j (flip j t) = t)
    (into : ∀ x ∈ pairs, flip x.2 x.1 ∈ single)
    (creates : ∀ x ∈ pairs, hit (flip x.2 x.1) x.2)
    (unique : ∀ t ∈ single, ∀ j k, hit t j → hit t k → j = k) :
    pairs.card ≤ single.card := by
  refine card_le_card_of_injOn (fun x => flip x.2 x.1) into ?_
  intro x hx y hy h
  change flip x.2 x.1 = flip y.2 y.1 at h
  have other : hit (flip x.2 x.1) y.2 := by
    rw [h]
    exact creates y hy
  have same := unique _ (into _ hx) _ _ (creates x hx) other
  apply Prod.ext _ same
  rw [same] at h
  have eq := congrArg (flip y.2) h
  simpa only [inv] using eq

/-- Conditional exponential moment step, after logarithms. -/
theorem weighted (v M a L r b : ℝ)
    (hv : 0 ≤ v) (hu : v ≤ 1) (hl : 0 ≤ L) (hb : 1 ≤ b)
    (he : v*r ≤ 1) (hm : a*M ≤ L + (b-1)*r) :
    a*(v*M) ≤ L + b-1 := by
  have h₁ := mul_le_mul_of_nonneg_left hm hv
  have h₂ := mul_le_mul_of_nonneg_right hu hl
  have h₃ := mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hb)
  linarith

#print axioms singleHit
#print axioms weighted
end CornerSharing

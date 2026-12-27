import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace Preview
open Finset
variable {L E : Type} [DecidableEq L] [Fintype L]

def across (x y : L) (f : L → Bool) : ℕ :=
  if f x = true ∧ f y = false then 1 else 0

def flip (x : L) : Equiv.Perm (L → Bool) where
  toFun f := Function.update f x (!f x)
  invFun f := Function.update f x (!f x)
  left_inv f := by
    funext y
    by_cases h : y = x <;> simp [h]
  right_inv f := by
    funext y
    by_cases h : y = x <;> simp [h]

lemma timesFour {x y : L} (ne : x ≠ y) :
    4*(∑ f : L → Bool, across x y f) = Fintype.card (L → Bool) := by
  have each (f : L → Bool) :
      across x y f + across x y (flip x f) + across x y (flip y f)
      + across x y (flip y (flip x f)) = 1 := by
    cases p : f x <;> cases q : f y <;> simp [across, flip, ne, Ne.symm ne, p, q]
  have h := congrArg (fun a : (L → Bool) → ℕ => ∑ f, a f) (funext each)
  simp only [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  rw [Equiv.sum_comp (flip x) (fun f => across x y (flip y f)),
      Equiv.sum_comp (flip y) (across x y), Equiv.sum_comp (flip x) (across x y)] at h
  simp only [Nat.cast_id] at h
  omega

/-- Edges are indexed separately even if label pairs repeat. Choose
    a single direction so the two density factors will be local. -/
theorem directed (edges : Finset E) (src tgt : E → L)
    (sep : ∀ e ∈ edges, src e ≠ tgt e) :
    ∃ f : L → Bool, edges.card ≤ 4*(∑ e ∈ edges, across (src e) (tgt e) f) := by
  by_contra! bad
  have h := sum_lt_sum_of_nonempty (univ_nonempty (α := L → Bool))
    (fun f _ => bad f)
  rw [← mul_sum, sum_comm, mul_sum] at h
  have he : (∑ e ∈ edges, 4*(∑ f, across (src e) (tgt e) f)) =
      ∑ _e ∈ edges, Fintype.card (L → Bool) :=
    sum_congr rfl (fun e he => timesFour (sep e he))
  rw [he] at h
  simp [Nat.mul_comm] at h

#print axioms directed
end Preview

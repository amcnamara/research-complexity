import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace LocalFrames
open Finset

/-- Any unresolved symbol at a high-degree vertex must see the entire
shared palette. The stopping test counts incompatible pairs, not edges. -/
theorem compatible {I C : Type*} [Fintype I] [DecidableEq C]
    (neighbors : I → Finset I) (options : I → Finset C)
    (symbol : I → C) (ok : C → C → Prop) [DecidableRel ok]
    (D : ℕ) (i : I)
    (stop : (∑ j ∈ neighbors i, ((options j).filter
      (fun b => ¬ok (symbol i) b)).card) < D)
    (many : D ≤ ((neighbors i).filter (fun j => options j = options i)).card)
    (b : C) (hb : b ∈ options i) :
    ok (symbol i) b := by
  classical
  by_contra no
  let S := (neighbors i).filter (fun j => options j = options i)
  apply not_le_of_gt stop
  refine many.trans ?_
  change S.card ≤ _
  have he : S.card = ∑ _j ∈ S, (1 : ℕ) := by simp
  rw [he]
  refine (sum_le_sum ?_).trans (sum_le_sum_of_subset_of_nonneg
    (filter_subset _ _) (by intros; exact Nat.zero_le _))
  intro j hj
  apply card_pos.mpr
  exact ⟨b, mem_filter.mpr ⟨by rwa [(mem_filter.mp hj).2], no⟩⟩

/-- If all edge hits are too small, averaging intersections contradicts
the independence upper bound. The inputs are sums of inclusion powers. -/
theorem sparse (vertices edges theta m : ℝ) (hm : 1 ≤ m)
    (ht : 0 < theta)
    (keep : theta * m ≤ vertices)
    (drop : edges ≤ theta / 2)
    (small : vertices - edges ≤ theta / 4 * m) : False := by
  nlinarith

/-- Certificate for the corner law: 3 times the squared affinity against
a product is bounded by the top eigenvalue of the two-by-two matrix. -/
theorem corner (u v : ℝ) (hu : u^2 + v^2 = 1) :
    (u+v)^2 + u^2 ≤ 8/3 := by
  nlinarith [sq_nonneg (2*u - 3*v), sq_nonneg v]

#print axioms compatible
#print axioms sparse
#print axioms corner
end LocalFrames

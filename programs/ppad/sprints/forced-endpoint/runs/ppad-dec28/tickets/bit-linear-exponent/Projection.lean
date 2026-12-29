import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace LinearProjection
open Finset

variable {A Y : Type} [DecidableEq A]

/-- F V is the average with just the coordinates in V retained. -/
def part (s : Finset A) (F : Finset A → ℝ) : ℝ :=
  ∑ t ∈ s.powerset, (-1:ℝ)^(s.card-t.card) * F t

theorem peel (s : Finset A) (a : A) (ha : a ∉ s) (F : Finset A → ℝ) :
    part (insert a s) F = part s (fun t => F (insert a t)) - part s F := by
  unfold part
  rw [sum_powerset_insert ha, card_insert_of_not_mem ha, add_comm, sub_eq_add_neg,
    ← sum_neg_distrib]
  congr 1
  · refine sum_congr rfl fun t ht => ?_
    have h : a ∉ t := fun h => ha (mem_powerset.mp ht h)
    rw [card_insert_of_not_mem h, Nat.add_sub_add_right]
  · refine sum_congr rfl fun t ht => ?_
    have h := card_le_card (mem_powerset.mp ht)
    rw [show s.card+1-t.card = s.card-t.card+1 by omega, pow_succ]
    simp

theorem recover (s : Finset A) (F : Finset A → ℝ) :
    ∑ u ∈ s.powerset, part u F = F s := by
  induction s using Finset.induction_on generalizing F with
  | empty => simp [part]
  | @insert a s ha ih =>
    rw [sum_powerset_insert ha]
    have e : ∑ u ∈ s.powerset, part (insert a u) F =
        ∑ u ∈ s.powerset, (part u (fun t => F (insert a t)) - part u F) := by
      exact sum_congr rfl fun u hu => peel u a (fun h => ha (mem_powerset.mp hu h)) F
    rw [e, sum_sub_distrib, ih, ih, add_sub_cancel]

/-- The premise identifies the two coordinate averages after integrating a.
It is enough to check that identity before projecting. -/
theorem cancel (s : Finset A) (a : A) (ha : a ∉ s) (ys : Finset Y) (w : Y → ℝ)
    (F : Y → Finset A → ℝ)
    (avg : ∀ t ∈ s.powerset,
      ∑ y ∈ ys, w y * F y (insert a t) = ∑ y ∈ ys, w y * F y t) :
    ∑ y ∈ ys, w y * part (insert a s) (F y) = 0 := by
  simp_rw [peel s a ha, mul_sub, sum_sub_distrib]
  apply sub_eq_zero.mpr
  unfold part
  simp only [mul_sum]
  rw [sum_comm, sum_comm (s := ys)]
  apply sum_congr rfl
  intro t ht
  simp_rw [mul_left_comm (w _)]
  rw [← mul_sum, ← mul_sum, avg t ht]

omit [DecidableEq A] in
/-- In any surviving moment monomial, every used coordinate is repeated. -/
theorem repeats (s : Finset A) (count : A → ℕ) (h : ∀ a ∈ s, 2 ≤ count a)
    (j t : ℕ) (total : ∑ a ∈ s, count a = j*t) :
    j*t ≤ 2*(j*t - s.card) := by
  have two : ∑ _a ∈ s, 2 ≤ ∑ a ∈ s, count a := sum_le_sum h
  simp only [sum_const, smul_eq_mul, total] at two
  omega

end LinearProjection

#print axioms LinearProjection.recover
#print axioms LinearProjection.cancel
#print axioms LinearProjection.repeats

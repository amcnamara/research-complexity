import Mathlib.Data.Rat.Lemmas
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- Only the fixed comparison and the structural test on exposed vertex lists. -/
namespace Anchor
open Finset

theorem margin (a t : ℚ) (ha : a = 2 ∨ a = -2) :
    (2 ≤ t → max (4*a) 0 + 4 ≤ 4*t + 2*a) ∧
    (t ≤ 0 → 4*t + 2*a + 4 ≤ max (4*a) 0) := by
  rcases ha with h | h <;> rw [h]
  · rw [max_eq_left (by norm_num : (0 : ℚ) ≤ 4 * 2)]
    constructor <;> intro <;> linarith
  · rw [max_eq_right (by norm_num : (4 : ℚ) * -2 ≤ 0)]
    constructor <;> intro <;> linarith

theorem bothOn (b c x z : ℚ) (h : c + 4 ≤ b) (low : z - 2 ≤ x) :
    c < b ∧ c+z < b+x ∧ max (b+x) (c+z) = max b c + x := by
  have l : c < b := by linarith
  have r : c+z < b+x := by linarith
  exact ⟨l, r, by rw [max_eq_left r.le, max_eq_left l.le]⟩

theorem bothOff (b c x z : ℚ) (h : b + 4 ≤ c) (high : x ≤ z + 2) :
    b < c ∧ b+x < c+z ∧ max (b+x) (c+z) = max b c + z := by
  have l : b < c := by linarith
  have r : b+x < c+z := by linarith
  exact ⟨l, r, by rw [max_eq_right r.le, max_eq_right l.le]⟩

theorem missed (a t : ℚ) (ha : a ≤ 0) (ht : t ≤ -2) :
    4*t + 2*a + 4 ≤ max (4*a) 0 := by
  linarith [le_max_right (4*a) 0]

theorem offsets {I : Type} (items : Finset I) (L R x dummy : I → ℚ)
    (z price score : ℚ) (chosen : ∀ i ∈ items, L i = R i + (x i + dummy i))
    (paid : ∑ i ∈ items, dummy i = z) (target : ∑ i ∈ items, x i = score) :
    (∑ i ∈ items, L i) + z = (∑ i ∈ items, R i) + 2*z + score ∧
    ((∑ i ∈ items, L i) + z) - ((∑ i ∈ items, R i) + 2*z + price)
      = score - price := by
  have e := sum_congr (rfl : items = items) chosen
  rw [sum_add_distrib, sum_add_distrib, paid, target] at e
  constructor <;> linarith

theorem errorRay (m a : ℚ) (hm : 2 ≤ m) (ha : a ≤ -2) :
    2 * (m*a + m + 1) + 1 < 0 := by
  nlinarith [mul_le_mul_of_nonneg_left ha (by linarith : 0 ≤ m)]

section Layers
variable {I V : Type} [Fintype I] [DecidableEq I]
variable (value : I → V → ℚ) (top : I → ℚ) (color : I → V → ZMod 2)

omit [DecidableEq I] in
theorem totalTop (bound : ∀ i v, value i v ≤ top i) (u : I → V) :
    (∑ i, value i (u i)) = (∑ i, top i) ↔ ∀ i, value i (u i) = top i := by
  constructor
  · intro h i
    by_contra ne
    have small : (∑ j, value j (u j)) < ∑ j, top j :=
      sum_lt_sum (fun j _ => bound j (u j))
        ⟨i, mem_univ i, lt_of_le_of_ne (bound i (u i)) ne⟩
    exact small.ne h
  · exact fun h => sum_congr rfl fun i _ => h i

/-- A parity tie among maximizing tuples is equivalent to a tie in one
    factor. The tuple's elements are vertices of the individual factors. -/
theorem parityTie (bound : ∀ i v, value i v ≤ top i)
    (pick : I → V) (wins : ∀ i, value i (pick i) = top i) :
    (∃ u v : I → V,
       (∑ i, value i (u i)) = (∑ i, top i) ∧
       (∑ i, value i (v i)) = (∑ i, top i) ∧
       (∑ i, color i (u i)) ≠ ∑ i, color i (v i)) ↔
    (∃ i a b, value i a = top i ∧ value i b = top i ∧ color i a ≠ color i b) := by
  constructor
  · rintro ⟨u, v, hu, hv, diff⟩
    have left := (totalTop value top bound u).mp hu
    have right := (totalTop value top bound v).mp hv
    by_contra none
    apply diff
    exact sum_congr rfl fun i _ => by
      by_contra bad
      exact none ⟨i, u i, v i, left i, right i, bad⟩
  · rintro ⟨i, a, b, ha, hb, bad⟩
    have keep (v : V) (ok : value i v = top i) :
        (∑ j, value j (Function.update pick i v j)) = ∑ j, top j := by
      apply (totalTop value top bound _).mpr
      intro j
      by_cases e : j = i
      · subst j
        simpa using ok
      · simpa [Function.update_of_ne e] using wins j
    refine ⟨_, _, keep a ha, keep b hb, ?_⟩
    intro eq
    have outside :
        (∑ j ∈ univ.erase i, color j (Function.update pick i a j)) =
        (∑ j ∈ univ.erase i, color j (Function.update pick i b j)) := by
      refine sum_congr rfl ?_
      intro j hj
      simp [Function.update_of_ne (mem_erase.mp hj).1]
    rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase _ (fun j =>
      color j (Function.update pick i b j)) (mem_univ i), outside] at eq
    exact bad (by simpa using add_right_cancel eq)

end Layers

theorem unitSpan (bottom upper b height : ℚ)
    (tie : bottom + height*b = upper + (height+1)*b) :
    bottom = upper + b := by linarith

#print axioms margin
#print axioms bothOn
#print axioms bothOff
#print axioms missed
#print axioms offsets
#print axioms errorRay
#print axioms totalTop
#print axioms parityTie
#print axioms unitSpan
end Anchor

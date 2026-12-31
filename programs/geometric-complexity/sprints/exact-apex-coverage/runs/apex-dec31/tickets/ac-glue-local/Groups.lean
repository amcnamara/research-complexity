import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalApex.Groups
open Finset
variable {I J : Type}

/-- If no slot detects a support difference, a single positive
    epsilon works for all physical inequalities. -/
theorem move (s : Finset I) (b a : I → ℝ) (hb : ∀ i, 0 ≤ b i)
    (ha : ∀ i, 0 ≤ a i) (incl : ∀ i, 0 < a i → 0 < b i) :
    ∃ e : ℝ, 0 < e ∧ ∀ i ∈ s, 0 ≤ b i - e * a i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨e,he,hgood⟩ := ih
    have single : ∃ t : ℝ, 0 < t ∧ t * a i ≤ b i := by
      by_cases hi : 0 < a i
      · exact ⟨b i / a i, div_pos (incl i hi) hi,
          (div_mul_cancel₀ (b i) hi.ne').le⟩
      · exact ⟨1, one_pos, by simpa using (le_of_not_gt hi).trans (hb i)⟩
    obtain ⟨t,ht,hbnd⟩ := single
    refine ⟨min e t, lt_min he ht, ?_⟩
    intro j hj
    rcases mem_insert.mp hj with rfl | h
    · exact sub_nonneg.mpr
        ((mul_le_mul_of_nonneg_right (min_le_right _ _) (ha j)).trans hbnd)
    · exact sub_nonneg.mpr
        ((mul_le_mul_of_nonneg_right (min_le_left _ _) (ha j)).trans
          (sub_nonneg.mp (hgood j h)))

/-- The slots of the summed marked rows are b. A violation by every
    such move forces a slot positive on a and zero at all the marks. -/
theorem detectingSlot (s : Finset I) (marks : Finset J) (f : J → I → ℝ)
    (a : I → ℝ) (hf : ∀ j ∈ marks, ∀ i, 0 ≤ f j i) (ha : ∀ i, 0 ≤ a i)
    (obstruction : ∀ e : ℝ, 0 < e →
      (∀ i ∈ s, 0 ≤ (∑ j ∈ marks, f j i) - e * a i) → False) :
    ∃ i ∈ s, 0 < a i ∧ ∀ j ∈ marks, f j i = 0 := by
  classical
  let b (i : I) := ∑ j ∈ marks, f j i
  have hb : ∀ i, 0 ≤ b i := fun i => sum_nonneg (fun j hj => hf j hj i)
  by_contra no
  let c (i : I) := if i ∈ s then a i else 0
  have hc : ∀ i, 0 ≤ c i := by
    intro i
    unfold c
    split
    · exact ha i
    · exact le_rfl
  have incl : ∀ i, 0 < c i → 0 < b i := by
    intro i hi
    by_cases h : i ∈ s
    · have pos : 0 < a i := by simpa [c,h] using hi
      by_contra hle
      apply no
      refine ⟨i,h,pos,?_⟩
      intro j hj
      have hval : f j i ≤ b i :=
        single_le_sum (f := fun u => f u i) (fun u hu => hf u hu i) hj
      exact le_antisymm (hval.trans (le_of_not_gt hle)) (hf j hj i)
    · simp [c,h] at hi
  obtain ⟨e,he,hstep⟩ := move s b c hb hc incl
  apply obstruction e he
  intro i hi
  simpa [b,c,hi] using hstep i hi

/-- The marked obstruction used above follows from a valid gap on the
    whole constrained cone and the linear gap of the proposed move. -/
theorem impossible {g e : ℝ} (hg : 0 < g) (he : 0 < e)
    (h : 0 ≤ 0 - e*g) : False := by linarith [mul_pos he hg]

/-- Each available event has small separated-layer probability by
    the rectangle estimate. Events may overlap arbitrarily. -/
theorem unionBound (events : Finset I) (p : I → ℝ) (fraction eta : ℝ)
    (cover : fraction ≤ ∑ i ∈ events, p i)
    (per : ∀ i ∈ events, 3 * p i ≤ 4 * eta) :
    3 * fraction ≤ 4 * events.card * eta := by
  have h := sum_le_sum per
  rw [← mul_sum, sum_const, nsmul_eq_mul] at h
  linarith

/-- The nonzero shift loses strictly at the outer minimum. -/
theorem maskGap {d T u : ℝ} (hp : 0 < T) (hd : |d| ≤ T/4)
    (hu : u = T ∨ u = -T) :
    max d 0 < max (max (d+u) 0) (max (d-u) 0) := by
  rw [abs_le] at hd
  rcases hu with rfl | rfl
  · exact lt_of_lt_of_le (max_lt (by linarith) (by linarith) : max d 0 < d+u)
      ((le_max_left _ _).trans (le_max_left _ _))
  · exact lt_of_lt_of_le (max_lt (by linarith) (by linarith) : max d 0 < d - -T)
      ((le_max_left _ _).trans (le_max_right _ _))

theorem activeSlots (x y : ℝ) :
    max (x-y+0) 0 - (x-y+0) = max x y - x ∧
    max (x-y+0) 0 - 0 = max x y - y := by
  rcases le_total x y with h | h
  · rw [add_zero, max_eq_right (sub_nonpos.mpr h), max_eq_right h]
    constructor <;> ring
  · rw [add_zero, max_eq_left (sub_nonneg.mpr h), max_eq_left h]
    constructor <;> ring

theorem maskCost [DecidableEq J] (s : Finset I) (outer inner : I → J) (extra : J) :
    (insert extra ((s.image outer) ∪ (s.image inner))).card ≤ 2*s.card+1 := by
  have a := card_insert_le extra ((s.image outer) ∪ (s.image inner))
  have b := card_union_le (s.image outer) (s.image inner)
  have c : (s.image outer).card ≤ s.card := card_image_le
  have d : (s.image inner).card ≤ s.card := card_image_le
  omega

#print axioms move
#print axioms detectingSlot
#print axioms impossible
#print axioms unionBound
#print axioms maskGap
#print axioms activeSlots
#print axioms maskCost
end LocalApex.Groups

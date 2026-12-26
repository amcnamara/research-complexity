import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.Pi
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Retrospective exposure in feedback.md. Pair masks differing at a single bit.
All sums over masks are unnormalized expectations times the number of masks.
-/

namespace PhotonReveal
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def flipBit (i : ι) : (ι → Bool) ≃ (ι → Bool) where
  toFun w j := if j = i then !(w j) else w j
  invFun w j := if j = i then !(w j) else w j
  left_inv w := by
    funext j
    by_cases h : j = i <;> simp [h]
  right_inv w := by
    funext j
    by_cases h : j = i <;> simp [h]

noncomputable def part (a : ι → ℝ) (w : ι → Bool) (i : ι) : ℝ :=
  if w i then a i else 0

noncomputable def seen (a : ι → ℝ) (w : ι → Bool) : ℝ :=
  ∑ i, part a w i

variable (a : ι → ℝ) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, a i ≤ 1)

omit [Fintype ι] in
theorem pair (i : ι) (w : ι → Bool) :
    part a w i + part a (flipBit i w) i = a i := by
  cases h : w i <;> simp [part, flipBit, h]

include ha in
omit [Fintype ι] [DecidableEq ι] in
theorem part_nonneg (w : ι → Bool) (i : ι) : 0 ≤ part a w i := by
  unfold part
  split
  · exact ha i
  · exact le_rfl

include ha in
omit [DecidableEq ι] in
theorem seen_nonneg (w : ι → Bool) : 0 ≤ seen a w :=
  sum_nonneg (fun i _ => part_nonneg a ha w i)

include ha hb in
theorem move (i : ι) (w : ι → Bool) : seen a (flipBit i w) ≤ seen a w + 1 := by
  calc
    _ ≤ ∑ j, (part a w j + if j = i then (1 : ℝ) else 0) := by
      apply sum_le_sum
      intro j _
      by_cases h : j = i
      · subst j
        have := pair a i w
        rw [if_pos rfl]
        linarith [hb i, part_nonneg a ha w i]
      · simp [part, flipBit, h]
    _ = _ := by simp [sum_add_distrib, seen]

include ha in
omit [DecidableEq ι] in
theorem ratio (w : ι → Bool) (i : ι) (b : ℝ) (h : seen a w ≤ b) :
    part a w i / b ≤ part a w i / seen a w := by
  rcases (seen_nonneg a ha w).eq_or_lt with hz | hz
  · have hpart : part a w i ≤ seen a w :=
      single_le_sum (f := part a w) (fun j _ => part_nonneg a ha w j) (mem_univ i)
    rw [le_antisymm (hpart.trans hz.ge) (part_nonneg a ha w i), zero_div, zero_div]
  · exact div_le_div_of_nonneg_left (part_nonneg a ha w i) hz h

theorem twice_mean :
    2 * (∑ w, seen a w) = ∑ _w : ι → Bool, ∑ i, a i := by
  simp only [seen]
  rw [sum_comm, sum_comm (s := univ) (t := univ) (f := fun (_ : ι → Bool) i => a i), mul_sum]
  apply sum_congr rfl
  intro i _
  rw [two_mul]
  conv_lhs => rhs; rw [← Equiv.sum_comp (flipBit i) (fun w => part a w i)]
  rw [← sum_add_distrib]
  simp only [pair]


include ha hb in
theorem paired_ratio (i : ι) :
    (∑ w : ι → Bool, a i / (seen a w + 1)) ≤
      2 * (∑ w : ι → Bool, part a w i / seen a w) := by
  rw [two_mul]
  conv_rhs =>
    rhs
    rw [← Equiv.sum_comp (flipBit i) (fun w => part a w i / seen a w)]
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro w _
  have h := add_le_add (ratio a ha w i (seen a w + 1) (by linarith))
    (ratio a ha (flipBit i w) i (seen a w + 1) (move a ha hb i w))
  rw [← add_div, pair] at h
  exact h

include ha hb in
theorem reciprocal :
    (∑ w : ι → Bool, (∑ i, a i) / (seen a w + 1)) ≤
      2 * (∑ _w : ι → Bool, (1:ℝ)) := by
  simp only [sum_div]
  rw [sum_comm]
  refine (sum_le_sum (s := univ) (fun i _ => paired_ratio a ha hb i)).trans ?_
  rw [← mul_sum, sum_comm]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  apply sum_le_sum
  intro w _
  rw [← sum_div]
  change seen a w / seen a w ≤ 1
  by_cases hz : seen a w = 0
  · simp [hz]
  · rw [div_self hz]

theorem quadratic (s r : ℝ) (hr : 0 ≤ r) :
    (s-2*(r+1))^2 / (2*(r+1)) =
      s/2 * (s/(r+1)) - 2*s + 2*r + 2 := by
  have h : r + 1 ≠ 0 := by positivity
  field_simp
  ring

include ha hb in
theorem reference :
    (∑ w : ι → Bool, ((∑ i, a i) - 2*(seen a w + 1))^2 / (2*(seen a w + 1))) ≤
      2 * (∑ _w : ι → Bool, (1:ℝ)) := by
  let s := ∑ i, a i
  have hs : 0 ≤ s := sum_nonneg (fun i _ => ha i)
  have hr := mul_le_mul_of_nonneg_left (reciprocal a ha hb) (show 0 ≤ s/2 by positivity)
  simp_rw [fun w => quadratic (∑ i, a i) (seen a w) (seen_nonneg a ha w)]
  rw [sum_add_distrib, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum, twice_mean]
  simp only [sum_const, nsmul_eq_mul, mul_one] at hr ⊢
  dsimp [s] at hr ⊢
  linarith

#print axioms PhotonReveal.twice_mean
#print axioms PhotonReveal.reciprocal
#print axioms PhotonReveal.reference

end PhotonReveal

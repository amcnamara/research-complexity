import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DensePools
open Finset

variable {I Z : Type*} [Fintype I] [Fintype Z]

/-- The claimed mask is present with strict majority. Here w already
    excludes all masks containing h. The disagreement sum is the sum
    of the smaller marginal masses for coordinatewise majority bits. -/
theorem majority (v : Z → I → Bool) (b : I → Bool) (w : Z → ℝ)
    (hw : ∀ z, 0 ≤ w z)
    (small : 2 * (∑ i, ∑ z, if v z i = b i then (0 : ℝ) else w z) < ∑ z, w z) :
    (∑ z, w z) < 2 * (∑ z, if v z = b then w z else (0 : ℝ)) := by
  classical
  have cover : (∑ z, w z) ≤ (∑ z, if v z = b then w z else (0 : ℝ)) +
      ∑ i, ∑ z, if v z i = b i then (0 : ℝ) else w z := by
    rw [sum_comm (s := (univ : Finset I)), ← sum_add_distrib]
    apply sum_le_sum
    intro z _
    by_cases good : v z = b
    · simp [good]
    · rw [if_neg good, zero_add]
      have h : ∃ i, v z i ≠ b i := by
        by_contra! he
        exact good (funext he)
      obtain ⟨i, hi⟩ := h
      have hn (j : I) (_ : j ∈ univ) : 0 ≤ (if v z j = b j then (0 : ℝ) else w z) := by
        split_ifs <;> first | exact le_rfl | exact hw z
      simpa only [if_neg hi] using single_le_sum hn (mem_univ i)
  linarith

/-- At a positive weight the clipped marginal is exactly a binary vote. -/
theorem binary_vote (t x q : ℝ) (hq : 0 < q) (hsmall : q ≤ t - 2*min x (t-x)) :
    min q (max 0 (2*x-t)) = if t < 2*x then q else 0 := by
  split_ifs with h
  · rw [min_eq_right (by linarith : t-x ≤ x)] at hsmall
    exact min_eq_left (le_trans (by linarith : q ≤ 2*x-t) (le_max_right _ _))
  · rw [max_eq_left (by linarith : 2*x-t ≤ 0)]
    exact min_eq_right hq.le

/-- A full copy of the top pattern supplies the second maximum in (4).
    Smaller positive codes are at least one unit lower; partial copies of
    the top pattern must have the same bit. -/
theorem boosted_max [Nonempty I] (scaled code bit : I → ℝ) (i : I)
    (hu : ∀ j, 0 ≤ scaled j ∧ scaled j ≤ scaled i)
    (hc : ∀ j, 0 ≤ code j) (hb : ∀ j, 0 ≤ bit j ∧ bit j ≤ 1)
    (sep : ∀ j, scaled j = 0 ∨ (code j = code i ∧ bit j = bit i) ∨ code j + 1 ≤ code i) :
    univ.sup' univ_nonempty (fun j => scaled j * (code j + bit j)) =
    scaled i * (code i + bit i) := by
  apply le_antisymm
  · refine sup'_le _ _ ?_
    intro j _
    rcases sep j with hz | ⟨he, he'⟩ | gap
    · rw [hz, zero_mul]
      exact mul_nonneg (hu i).1 (add_nonneg (hc i) (hb i).1)
    · rw [he, he']
      exact mul_le_mul_of_nonneg_right (hu j).2 (add_nonneg (hc i) (hb i).1)
    · have le : code j + bit j ≤ code i + bit i := by linarith [(hb j).2, (hb i).1]
      exact mul_le_mul (hu j).2 le (add_nonneg (hc j) (hb j).1) (hu i).1
  · exact le_sup' (fun j => scaled j * (code j + bit j)) (mem_univ i)

/-- The selected copy may have scale larger than beta. One missing
    core coordinate suffices to fix the exact last weight. -/
theorem last_mass [Nonempty I] (p T : I → ℝ) (beta L : ℝ)
    (i : I) (hl : beta ≤ L) (hp : ∀ j, p j ≤ 1)
    (cond : ∀ j, (T j = 0 ∧ p j ≤ 1-beta) ∨ T j = L)
    (miss : T i = 0 ∧ p i = 1-beta) :
    min L (univ.inf' univ_nonempty (fun j => 1 - p j + T j)) = beta := by
  apply le_antisymm
  · refine (min_le_right _ _).trans ?_
    have h := inf'_le (fun j => 1 - p j + T j) (mem_univ i)
    exact h.trans (by linarith [miss.1, miss.2])
  · apply le_min hl
    refine le_inf' _ _ ?_
    intro j _
    rcases cond j with ⟨hx, hy⟩ | hf <;> linarith [hp j]

/-- For the third group the mass of the whole pool costs at most six
    times the largest available gap. The other groups omit an earlier bit. -/
theorem third_gap (a x y z gap : ℝ)
    (hs : x+y+z ≤ 2*a)
    (ha : a-x ≤ gap) (hb : x-y ≤ gap) (hc : y-z ≤ gap) :
    a ≤ 6*gap := by linarith

/-- The only new correction after adding up to two labels is linear
    in their hit count, even for an overlapping provisional pattern. -/
noncomputable def hit (s t j : ℝ) := t*(1-s) + (s-t)*j + j*(j-1)/2

theorem added (s t x y v : ℝ) :
    hit s t (x+v) - hit s t (y+v) = hit s t x - hit s t y + v*(x-y) := by
  unfold hit
  ring

/-- A one-label incidence on the row side suffices after summing
    the mixed terms over the entire assigned distribution. -/
theorem incidences (weight : Z → ℝ) (member : Z → I → ℝ) (x : I → ℝ) (d : ℝ) :
    (∑ z, weight z * ((∑ i, member z i * x i)*d)) =
    ∑ i, (∑ z, weight z * member z i) * (x i*d) := by
  simp only [sum_mul, mul_sum, ← mul_assoc]
  rw [sum_comm]

theorem budget (k L W total : ℝ) (hk : 0 ≤ k) (hw : W ≤ 27*L)
    (ht : total ≤ 2*W) : k*W + total ≤ 27*(k+2)*L := by
  nlinarith

/-- Exact interpolation of a terminal: the whole deficit splits into
    the amount used by the brackets and the remaining nonnegative factor. -/
theorem terminal (K L paid wrong p : ℝ) (hk : 0 < K)
    (hc : paid ≤ K*L) (hw : wrong = K*p) :
    0 ≤ L-paid/K ∧ wrong*L = p*paid + wrong*(L-paid/K) := by
  have h : paid/K ≤ L := (div_le_iff₀ hk).mpr (by linarith)
  refine ⟨sub_nonneg.mpr h, ?_⟩
  rw [hw, mul_sub, mul_comm K p, mul_assoc p K (paid / K), mul_div_cancel₀ _ hk.ne']
  ring

#print axioms majority
#print axioms binary_vote
#print axioms boosted_max
#print axioms last_mass
#print axioms third_gap
#print axioms added
#print axioms incidences
#print axioms budget
#print axioms terminal
end DensePools

import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProfileCheck

open Finset

/-- For a quarter-balanced left vector, h and k are masses of the
two translated planes, x and y the two different omitted entries.
The planes either coincide or are complementary. -/
theorem opposed (m h k x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (cases : (h = k ∧ 2 * (h - x - y) ≤ m) ∨ h + k = m) :
    (2*h-m-4*x) + (2*k-m-4*y) ≤ 0 := by
  rcases cases with ⟨eq, rem⟩ | eq <;> linarith

variable {G X J : Type*}

/-- Pairwise opposed scores have nonpositive average against any
half-balanced right vector. No independence of visible blocks is used. -/
theorem half_average [DecidableEq G] (s : Finset G) (e g : G → ℝ)
    (signs : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → e i + e j ≤ 0)
    (hg : ∀ i ∈ s, 0 ≤ g i) (half : ∀ i ∈ s, 2*g i ≤ ∑ j ∈ s, g j) :
    (∑ i ∈ s, g i * e i) ≤ 0 := by
  by_cases pos : ∃ i ∈ s, 0 < e i
  · obtain ⟨i, hi, he⟩ := pos
    have upper : (∑ j ∈ s.erase i, g j * e j) ≤ ∑ j ∈ s.erase i, g j * (-e i) := by
      refine sum_le_sum fun j hj => ?_
      obtain ⟨ne, mem⟩ := mem_erase.mp hj
      exact mul_le_mul_of_nonneg_left (by linarith only [signs i hi j mem ne]) (hg j mem)
    rw [← sum_mul] at upper
    have h : g i ≤ ∑ j ∈ s.erase i, g j := by
      linarith only [sum_erase_add s g hi, half i hi]
    rw [← sum_erase_add _ _ hi]
    linarith only [upper, mul_le_mul_of_nonneg_right h he.le]
  · refine sum_nonpos fun i hi => mul_nonpos_of_nonneg_of_nonpos (hg i hi) ?_
    exact le_of_not_gt fun he => pos ⟨i, hi, he⟩

private theorem cap_sum (l : Finset J) (v : J → ℝ) (t : ℝ)
    (ht : 0 ≤ t) (hv : ∀ j ∈ l, 0 ≤ v j) :
    min (∑ j ∈ l, v j) t ≤ ∑ j ∈ l, min (v j) t := by
  by_cases big : ∃ j ∈ l, t ≤ v j
  · obtain ⟨j, hj, high⟩ := big
    have h := single_le_sum (f := fun i => min (v i) t)
      (fun i hi => le_min (hv i hi) ht) hj
    exact (min_le_right _ _).trans ((le_min high le_rfl).trans h)
  · have h : (∑ i ∈ l, min (v i) t) = ∑ i ∈ l, v i :=
      sum_congr rfl fun i hi => min_eq_left (le_of_not_ge fun hi' => big ⟨i,hi,hi'⟩)
    rw [h]
    exact min_le_left _ _

/-- Global distance calculation, before projecting words to cells.
Here w is any [0,1]-valued cell test pulled back to the words,
c is its largest average on a plane, and v includes the label weights.
Only the hypothesis per_label uses the geometry of the eight cells. -/
theorem one_budget (s : Finset X) (l : Finset J) (p q w : X → ℝ)
    (v : J → X → ℝ) (mass : J → ℝ) (t c κ ε : ℝ)
    (ht : 0 ≤ t) (hc : c ≤ 1) (hk : 0 ≤ κ)
    (hw : ∀ x ∈ s, 0 ≤ w x ∧ w x ≤ 1)
    (hp : ∀ x ∈ s, p x ≤ t) (hv : ∀ j ∈ l, ∀ x ∈ s, 0 ≤ v j x)
    (pn : ∑ x ∈ s, p x = 1) (qn : ∑ x ∈ s, q x = 1)
    (tv : (∑ x ∈ s, |p x - q x|) ≤ 2*ε)
    (weights : ∑ j ∈ l, mass j = 1)
    (mixture : ∀ x ∈ s, q x = ∑ j ∈ l, v j x)
    (per_label : ∀ j ∈ l,
      (∑ x ∈ s, w x * min (v j x) t) ≤ c * (mass j + κ)) :
    (∑ x ∈ s, w x * p x) - c ≤ ε + l.card * κ := by
  have loss : (∑ x ∈ s, (p x - min (p x) (q x))) ≤ ε := by
    have ident (x : X) : 2 * (p x - min (p x) (q x)) =
        |p x - q x| + (p x - q x) := by
      rcases le_total (p x) (q x) with h|h
      · rw [min_eq_left h, abs_of_nonpos (sub_nonpos.mpr h)]
        ring
      · rw [min_eq_right h, abs_of_nonneg (sub_nonneg.mpr h)]
        ring
    have aux := sum_congr (s₁ := s) rfl (fun x _ => ident x)
    rw [← mul_sum, sum_add_distrib, sum_sub_distrib (f := p) (g := q), pn, qn] at aux
    linarith only [aux, tv]
  have point (x : X) (hx : x ∈ s) :
      w x * p x ≤ p x - min (p x) (q x) + ∑ j ∈ l, w x * min (v j x) t := by
    have dom : min (p x) (q x) ≤ ∑ j ∈ l, min (v j x) t := by
      have h : min (p x) (q x) ≤ min (q x) t :=
        le_min (min_le_right _ _) ((min_le_left _ _).trans (hp x hx))
      rw [mixture x hx] at h ⊢
      exact h.trans (cap_sum l _ t ht (fun j hj => hv j hj x hx))
    rw [← mul_sum]
    linarith only [mul_le_mul_of_nonneg_left dom (hw x hx).1,
      mul_le_mul_of_nonneg_right (hw x hx).2 (sub_nonneg.mpr (min_le_left (p x) (q x)))]
  have hsum := sum_le_sum point
  rw [sum_add_distrib, sum_comm (s := s) (t := l)] at hsum
  have paid := sum_le_sum per_label
  rw [← mul_sum, sum_add_distrib, weights, sum_const, nsmul_eq_mul] at paid
  have hk' : 0 ≤ (l.card : ℝ) * κ := mul_nonneg (Nat.cast_nonneg _) hk
  linarith only [loss, hsum, paid, mul_le_mul_of_nonneg_right hc hk']

#print axioms ProfileCheck.opposed
#print axioms ProfileCheck.half_average
#print axioms ProfileCheck.one_budget

end ProfileCheck

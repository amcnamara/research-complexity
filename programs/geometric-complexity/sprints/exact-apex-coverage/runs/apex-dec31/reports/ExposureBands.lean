import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ApexExposureBands

noncomputable def band (d b : ℝ) (f : ℝ → ℝ) :=
  2 * (f (-d/2) - f (-d)) / d - (f (-b) - f (-2*b)) / b

def hinge (c t : ℝ) := max (-t) c

theorem aff (d b m v : ℝ) (hd : 0 < d) (hb : 0 < b) :
    band d b (fun t => m*t+v) = 0 := by
  unfold band
  field_simp
  ring

theorem inside (d b c : ℝ) (hd : 0 < d) (hdc : d ≤ c) (hcb : c ≤ b) :
    band d b (hinge c) = 1 := by
  have hb : 0 < b := by linarith
  unfold band hinge
  rw [max_eq_right (by linarith : -(-d / 2) ≤ c),
      max_eq_right (by linarith : - -d ≤ c),
      max_eq_left (by linarith : c ≤ - -b),
      max_eq_left (by linarith : c ≤ -(-2*b))]
  field_simp
  ring

theorem outside (d b c : ℝ) (hd : 0 < d) (hdb : d ≤ b)
    (h : c ≤ d/2 ∨ 2*b ≤ c) : band d b (hinge c) = 0 := by
  have hb : 0 < b := by linarith
  unfold band hinge
  rcases h with h|h
  · rw [max_eq_left (by linarith : c ≤ -(-d / 2)),
        max_eq_left (by linarith : c ≤ - -d),
        max_eq_left (by linarith : c ≤ - -b),
        max_eq_left (by linarith : c ≤ -(-2*b))]
    field_simp
    ring
  · rw [max_eq_right (by linarith : -(-d / 2) ≤ c),
        max_eq_right (by linarith : - -d ≤ c),
        max_eq_right (by linarith : - -b ≤ c),
        max_eq_right (by linarith : -(-2*b) ≤ c)]
    simp

variable {I : Type*} [Fintype I]

theorem linear (d b m v : ℝ) (hd : 0 < d) (hb : 0 < b)
    (a c : I → ℝ) :
    band d b (fun t => m*t+v + ∑ i, a i * hinge (c i) t) =
      ∑ i, a i * band d b (hinge (c i)) := by
  have h := aff d b m v hd hb
  unfold band at h ⊢
  rw [show (∑ i, a i * (2 * (hinge (c i) (-d/2) - hinge (c i) (-d)) / d -
       (hinge (c i) (-b) - hinge (c i) (-2*b)) / b)) =
       2 * ((∑ i, a i * hinge (c i) (-d/2)) - ∑ i, a i * hinge (c i) (-d)) / d -
       ((∑ i, a i * hinge (c i) (-b)) - ∑ i, a i * hinge (c i) (-2*b)) / b by
         simp only [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_div]
         apply Finset.sum_congr rfl
         intro i _
         ring]
  linear_combination h

theorem isolated (d b m v : ℝ) (hd : 0 < d) (hdb : d ≤ b)
    (a c : I → ℝ) (chosen : Finset I)
    (here : ∀ i ∈ chosen, d ≤ c i ∧ c i ≤ b)
    (there : ∀ i ∉ chosen, c i ≤ d/2 ∨ 2*b ≤ c i) :
    band d b (fun t => m*t+v + ∑ i, a i * hinge (c i) t) =
      ∑ i ∈ chosen, a i := by
  rw [linear d b m v hd (hd.trans_le hdb) a c]
  symm
  calc
    _ = ∑ i ∈ chosen, a i * band d b (hinge (c i)) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [inside d b (c i) hd (here i hi).1 (here i hi).2, mul_one]
    _ = _ := by
      apply Finset.sum_subset (Finset.subset_univ _)
      intro i _ hn
      rw [outside d b (c i) hd hdb (there i hn), mul_zero]

theorem slack (d b v l : ℝ) (f : ℝ → ℝ) (hd : 0 < d)
    (conv : 2*f (-d/2) ≤ f (-d) + f 0)
    (low : l ≤ (f (-b) - f (-2*b)) / b)
    (support : v - d*l ≤ f (-d)) :
    d * band d b f ≤ f 0 - v := by
  unfold band
  rw [mul_sub, mul_div_cancel₀ _ hd.ne']
  linarith [mul_le_mul_of_nonneg_left low hd.le]

theorem total (w j d : ℝ) (a : I → ℝ)
    (width : w = ∑ i, a i) (part : ∀ i, d * a i ≤ j) :
    d * w ≤ Fintype.card I * j := by
  rw [width, Finset.mul_sum]
  simpa using Finset.sum_le_sum (s := Finset.univ) (fun i _ => part i)

theorem incidence (q g h s : ℕ) (a : g ≤ h * 2^q) (b : s ≤ g+g) :
    s ≤ 2*h*2^q := by
  rw [mul_assoc]
  omega

#print axioms aff
#print axioms inside
#print axioms outside
#print axioms linear
#print axioms isolated
#print axioms slack
#print axioms total
#print axioms incidence
end ApexExposureBands

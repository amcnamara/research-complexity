import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureContacts
open Finset

/-- A minimizing deficit cannot be negative if its scaled value dominates
the deficit at even one point in the same polytope. -/
theorem minimum {m d t : ℝ} (ht : 1 < t) (hd : m ≤ d)
    (h : 0 ≤ t*m-d) : 0 ≤ m := by
  by_contra! hn
  linarith [mul_neg_of_pos_of_neg (sub_pos.mpr ht) hn]

theorem contact {m d t : ℝ} (hm : m = 0) (hd : 0 ≤ d)
    (h : 0 ≤ t*m-d) : d = 0 := by
  rw [hm, mul_zero] at h
  linarith

/-- If one list element attains the bound on the sum of touching generators,
it attains it on each summand. -/
theorem all_zero {I : Type*} [Fintype I] (d : I → ℝ)
    (hd : ∀ i, 0 ≤ d i) (h : ∑ i, d i = 0) (i : I) : d i = 0 := by
  exact (sum_eq_zero_iff_of_nonneg (s := univ) (f := d)
    (fun j _ => hd j)).mp h i (mem_univ i)

/-- The sole choice of a scale on a finite list may be increased. -/
theorem larger {m d a b : ℝ} (hm : 0 ≤ m) (hab : a ≤ b)
    (h : 0 ≤ a*m-d) : 0 ≤ b*m-d := by
  linarith [mul_le_mul_of_nonneg_right hab hm]

theorem inward {h v g e : ℝ} (he : 0 < e)
    (hv : h = v) (ha : v-e*g ≤ h) : 0 ≤ g := by
  by_contra! hn
  linarith [mul_neg_of_pos_of_neg he hn]

theorem mix {h r z u : ℝ} :
    h-(u*r+(1-u)*z) = u*(h-r)+(1-u)*(h-z) := by ring

/-- Uniform recovery under a prescribed strict scale. -/
theorem prescribed {r z u t : ℝ} (ht : t*u = 1) :
    t*(u*r+(1-u)*z)-r=(t-1)*z := by
  rw [mul_add, ← mul_assoc, ht, ← mul_assoc t (1-u) z, mul_sub, ht]
  ring

theorem translate {r z a u : ℝ} :
    (u*r+(1-u)*z)-(1-u)*a=u*r+(1-u)*(z-a) := by ring

/-- The earlier two-body control has a strict margin away from the anchor. -/
theorem margin {z r cost : ℝ} (hz : 0 ≤ z) (h : z ≤ 6*r*cost) :
    z ≤ 16*r*cost-z := by linarith

#print axioms minimum
#print axioms contact
#print axioms all_zero
#print axioms larger
#print axioms inward
#print axioms mix
#print axioms prescribed
#print axioms translate
#print axioms margin
end MixtureContacts

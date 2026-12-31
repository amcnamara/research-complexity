import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Inequalities for the two sets of generator coordinates. -/
namespace PanelBank

open Finset

/-- A signed reading of the removed rows is fixed by three added coordinates. -/
theorem reading {W : Type*} [Fintype W] (p a b marker f : W → ℝ) (B : ℝ)
    (eq : ∀ w, p w = a w + b w + B * marker w) :
    (∑ w, f w * p w) - (∑ w, f w * a w) - (∑ w, f w * b w) =
      B * ∑ w, f w * marker w := by
  rw [← sum_sub_distrib, ← sum_sub_distrib, mul_sum]
  apply sum_congr rfl
  intro w _
  rw [eq w]
  ring

variable {T I : Type*} [Fintype T] [Fintype I]

/-- If all generator debits in one set have total budget one each, so does
their sum with budget the size of that set, even for signed entries. -/
theorem bankBound (q : T → I → ℝ) (w : T → ℝ)
    (hw : ∀ t, 0 ≤ w t)
    (cap : ∀ i, ∑ t, w t * max (q t i) 0 ≤ 1) :
    ∑ t, w t * (∑ i, q t i) ≤ (Fintype.card I : ℝ) := by
  simp_rw [mul_sum]
  rw [sum_comm]
  calc
    _ ≤ ∑ _i : I, (1 : ℝ) := by
      apply sum_le_sum
      intro i _
      exact le_trans (sum_le_sum fun t _ =>
        mul_le_mul_of_nonneg_left (le_max_left _ _) (hw t)) (cap i)
    _ = _ := by simp

/-- A fixed fraction of loss localized to the added coordinates caps all weighted tests. -/
theorem concentrated (q : T → I → ℝ) (w e old : T → ℝ) (d : ℝ)
    (hw : ∀ t, 0 ≤ w t)
    (cap : ∀ i, ∑ t, w t * max (q t i) 0 ≤ 1)
    (balance : ∀ t, e t = old t + ∑ i, q t i)
    (small : ∀ t, old t ≤ (1 - d) * e t) :
    d * (∑ t, w t * e t) ≤ (Fintype.card I : ℝ) := by
  refine le_trans ?_ (bankBound q w hw cap)
  rw [mul_sum]
  apply sum_le_sum
  intro t _
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (by linarith only [small t, balance t]) (hw t)

/-- Excess over one common threshold separates without a factor or threshold loss. -/
theorem excess (q : T → I → ℝ) (w e old : T → ℝ) (cut : ℝ)
    (hw : ∀ t, 0 ≤ w t)
    (cap : ∀ i, ∑ t, w t * max (q t i) 0 ≤ 1)
    (balance : ∀ t, e t = old t + ∑ i, q t i) :
    ∑ t, w t * (e t - cut) ≤
      (∑ t, w t * max (old t - cut) 0) + (Fintype.card I : ℝ) := by
  refine le_trans ?_ (add_le_add le_rfl (bankBound q w hw cap))
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro t _
  rw [← mul_add]
  apply mul_le_mul_of_nonneg_left _ (hw t)
  linarith only [balance t, le_max_left (old t - cut) 0]

#print axioms reading
#print axioms bankBound
#print axioms concentrated
#print axioms excess

omit [Fintype I] in
/-- A zero total excludes every term, including terms obtained from signed prices. -/
theorem localized {X : Type*} [Fintype X] (g : X → I → ℝ) (a : I → ℝ)
    (hg : ∀ x i, 0 ≤ g x i) (total : ∀ i, ∑ x, g x i = a i)
    (i : I) (inactive : a i = 0) (x : X) : g x i = 0 := by
  have h : g x i ≤ ∑ y, g y i :=
    single_le_sum (f := fun y => g y i) (fun y _ => hg y i) (mem_univ x)
  rw [total, inactive] at h
  exact le_antisymm h (hg x i)

/-- Even test-dependent signed charges cannot spend unobserved coordinates
when they are zero on every inactive coordinate. -/
theorem localCap (J : Finset I) (q : T → I → ℝ) (w e : T → ℝ)
    (hw : ∀ t, 0 ≤ w t) (charge : ∀ t, e t ≤ ∑ i, q t i)
    (inactive : ∀ t i, i ∉ J → q t i = 0)
    (cap : ∀ i, ∑ t, w t * q t i ≤ 1) :
    ∑ t, w t * e t ≤ (J.card : ℝ) := by
  calc
    _ ≤ ∑ t, w t * (∑ i ∈ J, q t i) := by
      apply sum_le_sum
      intro t _
      refine mul_le_mul_of_nonneg_left (le_trans (charge t) ?_) (hw t)
      exact (sum_subset (subset_univ J) (fun i _ hi => inactive t i hi)).symm.le
    _ ≤ ∑ _i ∈ J, (1 : ℝ) := by
      simp_rw [mul_sum]
      rw [sum_comm]
      exact sum_le_sum fun i _ => cap i
    _ = _ := by simp

#print axioms localized
#print axioms localCap
end PanelBank

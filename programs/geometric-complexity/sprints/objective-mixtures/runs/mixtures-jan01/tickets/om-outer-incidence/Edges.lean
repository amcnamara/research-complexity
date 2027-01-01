import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Readings and finite slack identities of edges.md. -/
namespace TightEdges

theorem low {p c : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 1) (hc : 0 ≤ c) (hc1 : c ≤ 1) :
    max 0 (p+c-1) ≤ p*c := by
  refine max_le (mul_nonneg hp hc) ?_
  nlinarith [mul_nonneg (sub_nonneg.mpr hp1) (sub_nonneg.mpr hc1)]

theorem high {w c : ℝ} (hw : 0 ≤ w) (hw1 : w ≤ 1) (hc : 0 ≤ c) (hc1 : c ≤ 1) :
    w*c ≤ min w c := by
  exact le_min (by nlinarith) (by nlinarith)

theorem clipBound {I E : Type*} [Fintype I] [Fintype E]
    (p c : I → ℝ) (w : E → ℝ) (a b : E → I)
    (hp : ∀ i, 0 ≤ p i ∧ p i ≤ 1) (hc : ∀ i, 0 ≤ c i ∧ c i ≤ 1)
    (hw : ∀ e, 0 ≤ w e ∧ w e ≤ 1)
    (h : 0 ≤ 1 - ∑ i, p i * c i + ∑ e, w e * min (c (a e)) (c (b e))) :
    0 ≤ 1 - ∑ i, max 0 (p i + c i - 1) + ∑ e, min (w e) (min (c (a e)) (c (b e))) := by
  refine le_trans h (add_le_add (sub_le_sub_left ?_ _) ?_)
  · exact Finset.sum_le_sum fun i _ => low (hp i).1 (hp i).2 (hc i).1 (hc i).2
  · exact Finset.sum_le_sum fun e _ => high (hw e).1 (hw e).2
      (le_min (hc _).1 (hc _).1) ((min_le_left _ _).trans (hc _).2)

/-- Each alternative belongs to one gate. The balance is used once per gate. -/
theorem slack {I A : Type*} [Fintype I] [Fintype A] [DecidableEq I]
    (g : A → I) (z φ : A → ℝ) (W B : I → ℝ) (c : I → A → ℝ)
    (h : ∀ i, (∑ a, if i = g a then z a else 0) = B i + ∑ a, c i a * z a) :
    (∑ i, B i * W i) - (∑ a, φ a * z a) =
      ∑ a, z a * (W (g a) - φ a - ∑ i, c i a * W i) := by
  have hv : (∑ i, B i * W i) =
      (∑ a, z a * W (g a)) - ∑ a, z a * ∑ i, c i a * W i := by
    calc
      _ = ∑ i, ((∑ a, if i = g a then z a else 0) - ∑ a, c i a * z a) * W i := by
        simp_rw [h, add_sub_cancel_right]
      _ = _ := by
        simp_rw [sub_mul, Finset.sum_sub_distrib, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm, Finset.sum_comm (s := Finset.univ (α := I))]
        congr 1
        · simp [ite_mul]
        · refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun i _ => ?_
          ring
  rw [hv]
  have he : (∑ a, φ a * z a) = ∑ a, z a * φ a :=
    Finset.sum_congr rfl fun a _ => mul_comm _ _
  simp_rw [mul_sub, Finset.sum_sub_distrib, he]
  ring

theorem shared {z t v : ℝ} (hz : 0 < z) (ht : 0 < t) (hv : v = 0) :
    0 < z * (t - v) := by
  exact mul_pos hz (by linarith)

#print axioms low
#print axioms high
#print axioms clipBound
#print axioms slack
#print axioms shared
end TightEdges

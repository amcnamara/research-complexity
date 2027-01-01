import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Levels
open Finset

-- If a comparison is strict after antisymmetrization, a direct
-- comparison or its reflected one was already strict.
theorem reflect (a b na nb : ℝ) (h : (a-na)/2 > (b-nb)/2) :
    a > b ∨ nb > na := by
  by_contra! hn
  linarith [hn.1, hn.2]

-- On one threshold interval a crossing has the stated length bound.
theorem crossing (x y a : ℝ) (ha : 0 ≤ a) (h : x-y ≤ a) :
    max 0 (x-y) ≤ a ∧ max 0 ((1-y)-(1-x)) ≤ a :=
  ⟨max_le ha h, max_le ha (by linarith)⟩

-- Use zero columns for missing threshold levels. No independence.
theorem union {I : Type} [Fintype I] {k : ℕ} (w f : I → ℝ)
    (e : I → Fin k → ℝ) (a : ℝ)
    (hw : ∀ i, 0 ≤ w i)
    (cover : ∀ i, f i ≤ ∑ j, e i j)
    (hb : ∀ j, (∑ i, w i * e i j) ≤ a) :
    ∑ i, w i * f i ≤ k*a := by
  calc
    _ ≤ ∑ i, w i * ∑ j, e i j :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cover i) (hw i)
    _ = ∑ j, ∑ i, w i * e i j := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ _j : Fin k, a := sum_le_sum fun j _ => hb j
    _ = k*a := by simp

-- The tie coefficient is common across all tied outcomes for this
-- segment. The residual fraction is feasible in the original box.
theorem resolve (p n a k : ℝ) (hk : 1 < k)
    (hp : p ≤ k*a) (hn : n ≤ k*(1-a)) :
    ∃ t b : ℝ, (0 ≤ t ∧ t ≤ 1) ∧ (0 ≤ b ∧ b ≤ 1) ∧
       k*a = p + (1-p-n)*t + (k-1)*b := by
  have hkp : 0 < k-1 := by linarith
  by_cases h : k*a-(k-1) ≤ p
  · refine ⟨0, (k*a-p)/(k-1), ⟨le_rfl, zero_le_one⟩,
        ⟨div_nonneg (by linarith) hkp.le, (div_le_one hkp).mpr (by linarith)⟩, ?_⟩
    rw [mul_div_cancel₀ _ hkp.ne']
    ring
  have pos : 0 < 1-p-n := by linarith
  refine ⟨(k*a-(k-1)-p)/(1-p-n), 1, ⟨div_nonneg (by linarith) pos.le,
    (div_le_one pos).mpr (by linarith)⟩, ⟨zero_le_one, le_rfl⟩, ?_⟩
  rw [mul_div_cancel₀ _ pos.ne']
  ring

#print axioms reflect
#print axioms crossing
#print axioms union
#print axioms resolve
end Levels

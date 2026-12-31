import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CompatibleColumns

/-- Each of two pairs of valid inequalities is attained simultaneously.
    If the sums of the two pairs of linear parts agree, saturation of the
    first pair forces saturation of the second, everywhere. Use coordinates
    on the affine hull, with constants absorbed into the right sides. -/
theorem pairTight {P : Type} (f g h k : P → ℝ) (a b c d : ℝ)
    (valid : ∀ p, f p ≤ a ∧ g p ≤ b ∧ h p ≤ c ∧ k p ≤ d)
    (same : ∀ p, f p + g p = h p + k p)
    (x y : P) (atX : f x = a ∧ g x = b) (atY : h y = c ∧ k y = d) :
    h x = c ∧ k x = d := by
  have ⟨_, _, hx, kx⟩ := valid x
  have ⟨fy, gy, _, _⟩ := valid y
  have eq : c + d ≤ a + b := by rw [← atY.1, ← atY.2, ← same y]; exact add_le_add fy gy
  have ex : a + b = h x + k x := by rw [← atX.1, ← atX.2, same x]
  constructor <;> linarith

/-- A triangular correction depends only on earlier entries. Given a
    signed combination compatible within each physical gate, its resulting
    vector determines all signed coefficients. The correction in the
    application is A times the entrywise positive part. -/
theorem uniqueGap {n : ℕ} (correction : (Fin n → ℝ) → Fin n → ℝ)
    (causal : ∀ i v w, (∀ j, j < i → v j = w j) → correction v i = correction w i)
    (g h : Fin n → ℝ) (same : g - correction g = h - correction h) : g = h := by
  funext i
  induction i using (measure (fun j : Fin n => j.val)).wf.induction with
  | h i ih =>
    have he := congrFun same i
    simp only [Pi.sub_apply, causal i g h ih] at he
    linarith

#print axioms pairTight
#print axioms uniqueGap
end CompatibleColumns

import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps in the fixed mixture dictionary obstruction.
The lifting, finite rank counts and the exposure argument are separate. -/
namespace MixtureCompletion

theorem guard_triple (total rest triple N δ : ℝ)
    (h : 0 < δ) (h1 : N*δ - δ/2 ≤ total)
    (h2 : rest ≤ (N-3)*δ + δ/5)
    (h3 : total = rest + triple) : 21*δ/10 < triple := by
  linarith

theorem guard_single (total rest slot N δ : ℝ)
    (h : 0 < δ) (h1 : N*δ - δ/2 ≤ total)
    (h2 : rest ≤ (N-1)*δ + δ/5)
    (h3 : total = rest + slot) : 0 < slot := by
  linarith

theorem mismatch (c K a b u : ℝ)
    (hc : 2*|c| ≤ K) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (hu : u = -1 ∨ u = 0 ∨ u = 1)
    (agree : a*u = 1 → a = b) :
    0 ≤ K*(1-a*u)+c*(a-b) := by
  have hL := neg_le_abs c
  have hR := le_abs_self c
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hu with rfl | rfl | rfl <;> norm_num at agree ⊢ <;> linarith

theorem slotIdentity (c K a b u : ℝ) :
    c*b + (K*(1-a*u)+c*(a-b)) = c*a + K*(1-a*u) := by ring

theorem contrast (x y z w : ℝ) :
    x*z - x*w - y*z + y*w = (x-y)*(z-w) := by ring

theorem extractNull (left right mid t ε v : ℝ)
    (h : mid = (1-t)*left + t*right + ε*v) :
    mid - (1-t)*left - t*right = ε*v := by linarith

theorem exposedLoss (N K p q : ℝ) (h : 0 ≤ K*N-(q+p)) (hp : p = K*N) :
    q ≤ 0 := by linarith

#print axioms guard_triple
#print axioms guard_single
#print axioms mismatch
#print axioms slotIdentity
#print axioms contrast
#print axioms extractNull
#print axioms exposedLoss
end MixtureCompletion

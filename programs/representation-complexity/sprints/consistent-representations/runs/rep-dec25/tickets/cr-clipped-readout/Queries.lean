import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

namespace ProductReadout

variable {X : Type*} [DecidableEq X]

def hit (f : X → X) (x y : X) : ℝ := if f x = y then 1 else 0

theorem hitProduct [Fintype X] (f g : X → X) (x z : X) :
    hit (g ∘ f) x z = ∑ y, hit f x y * hit g y z := by
  rw [Finset.sum_eq_single (f x)]
  · simp [hit]
  · intro y _ h
    rw [show hit f x y = 0 from if_neg (Ne.symm h), zero_mul]
  · simp

/-- A degree-r monomial is a single matrix entry of the action on tuples. -/
theorem parallel {r : ℕ} (f : X → X) (x y : Fin r → X) :
    ∏ i, hit f (x i) (y i) = hit (fun u i => f (u i)) x y := by
  by_cases h : (fun i => f (x i)) = y
  · subst y
    simp [hit]
  obtain ⟨i, hi⟩ := Function.ne_iff.mp h
  rw [Finset.prod_eq_zero (Finset.mem_univ i) (show hit f (x i) (y i) = 0 from
    if_neg hi)]
  exact (if_neg h).symm

/-- Accumulation of upper or lower off-diagonal blocks. -/
theorem shear {U V : Type*} [AddCommGroup V] (f g : U → V)
    (u : U) (v : V) :
    (fun p : U × V => (p.1, p.2 + g p.1))
       ((fun p : U × V => (p.1, p.2 + f p.1)) (u, v)) =
       (u, v + (f+g) u) := by
  simp [add_assoc]

/-- A bound uniform in the requested number of columns. -/
theorem capacity (k r t : ℝ) (hk : 0 ≤ k) (hr : 0 ≤ r) (ht : t ≤ k/2)
    (hl : min r k / 3 ≤ t) :
    k * min r k / 6 ≤ t*(k-t) := by
  have hn : 0 ≤ k-t := by linarith
  have hm : 0 ≤ min r k := le_min hr hk
  nlinarith [mul_le_mul_of_nonneg_right hl hn, mul_le_mul_of_nonneg_left ht hm]

#print axioms hitProduct
#print axioms parallel
#print axioms shear
#print axioms capacity
end ProductReadout

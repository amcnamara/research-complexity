import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectInterior

-- Two differences of type means give the stated variance contribution.
theorem fourTypes (a b μ : ℝ) :
    (a^2+b^2)/16 ≤
    ((a-μ)^2+(2*a-μ)^2+(a+b-μ)^2+(3*b-μ)^2)/4 := by
  have h1 : a^2 ≤ 2*((2*a-μ)^2+(a-μ)^2) := by
    linarith [sq_nonneg (3*a-2*μ)]
  have h2 : b^2 ≤ 2*((a+b-μ)^2+(a-μ)^2) := by
    linarith [sq_nonneg (2*a+b-2*μ)]
  linarith [sq_nonneg (2*a-μ), sq_nonneg (a+b-μ), sq_nonneg (3*b-μ)]

theorem center (L a b r : ℝ) (hr : 4 ≤ r) (hl : a^2+b^2 ≤ L) :
    L/2 ≤ L-(a+b)^2/r ∧ L-(a+b)^2/r ≤ L := by
  have hp : 0 < r := by linarith
  have hn : 0 ≤ L := by linarith [sq_nonneg a, sq_nonneg b]
  have h : (a+b)^2/r ≤ L/2 := by
    rw [div_le_iff₀ hp]
    linarith [mul_nonneg hn (sub_nonneg.mpr hr), sq_nonneg (a-b)]
  constructor <;> linarith [div_nonneg (sq_nonneg (a+b)) hp.le]

-- At each singleton, every incoming label is paired with every outgoing
-- label, using two different tight-mask differences in the physical law.
theorem averageChanges {I J : Type*} (s : Finset I) (t : Finset J)
    (x : I → ℝ) (y : J → ℝ) (hcard : t.card = s.card) (h : 0 < (s.card : ℝ)) :
    (∑ i ∈ s, ∑ j ∈ t, (x i-y j)) / (s.card : ℝ) =
       (∑ i ∈ s, x i) - ∑ j ∈ t, y j := by
  simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, hcard]
  rw [← Finset.mul_sum, ← mul_sub, mul_div_cancel_left₀ _ h.ne']

theorem outsidePair (u a b θ : ℝ) (h : a = b) : θ * (u*a-u*b) = 0 := by
  rw [h, sub_self, mul_zero]

theorem tightChange (old clear new θ : ℝ) (h : old = 0) (h' : clear = 0) :
    old+θ*(new-clear) = θ*new := by rw [h, h', sub_zero, zero_add]

theorem scaledColumn (g big support point θ : ℝ) (h : 0 < θ) (hg : big = θ*g) :
    (big+support-point)/θ = g+support/θ-point/θ := by
  rw [sub_div, add_div, hg, mul_div_cancel_left₀ _ h.ne']

theorem contractWin (u v x y t : ℝ) (h : u = v) (hxy : x ≤ y) (ht : 0 ≤ t) :
    (1-t)*u+t*x ≤ (1-t)*v+t*y := by
  rw [h]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hxy ht)

#print axioms fourTypes
#print axioms center
#print axioms averageChanges
#print axioms outsidePair
#print axioms tightChange
#print axioms scaledColumn
#print axioms contractWin
end DirectInterior

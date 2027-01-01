import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Local

/-- Any comparison preserving a positive average while strictly changing a
    supported reading must have both signs on this support. -/
theorem signs {I : Type} [Fintype I] (a f : I → ℝ)
    (ha : ∀ i, 0 < a i) (hz : ∑ i, a i*f i = 0)
    (k : I) (hk : f k ≠ 0) : (∃ i, f i < 0) ∧ (∃ i, 0 < f i) := by
  constructor
  · by_contra! no
    have h := Finset.single_le_sum (s := Finset.univ)
      (fun i _ => mul_nonneg (ha i).le (no i)) (Finset.mem_univ k)
    rw [hz] at h
    exact (not_le.mpr (mul_pos (ha k) (lt_of_le_of_ne (no k) (Ne.symm hk)))) h
  · by_contra! no
    have h := Finset.single_le_sum (s := Finset.univ)
      (fun i _ => mul_nonneg (ha i).le (neg_nonneg.mpr (no i))) (Finset.mem_univ k)
    simp only [mul_neg, Finset.sum_neg_distrib, hz, neg_zero] at h
    have s := mul_neg_of_pos_of_neg (ha k) (lt_of_le_of_ne (no k) hk)
    linarith

theorem kink (anchor x y u v m : ℝ)
    (eq : anchor + m*x + (1-m)*y = m*u + (1-m)*v)
    (hy : y < v) (hx : u < x) : v-u > y-x ∧ anchor = m*(u-x)+(1-m)*(v-y) := by
  constructor <;> linarith

theorem reverse (x m : ℝ) :
    x^2 + 2*m*(2*m-2*x) = (2*m-x)^2 := by ring

theorem segment (x y m t : ℝ) :
    let a := t*(2*m-2*x)
    x+a = (1-t)*x+t*(2*m-x) ∧
    y+2*m*a = (1-t)*y+t*(y+2*m*(2*m-2*x)) := by
  dsimp
  constructor <;> ring

theorem decreasing (x j a b : ℝ) (ha : |a| ≤ 1/8) (hb : |b| ≤ 1/8) :
    2*x-(2*(j+1)+1)+b < 2*x-(2*j+1)+a := by
  linarith [abs_le.mp ha, abs_le.mp hb]

theorem endpoints (x y j a b : ℝ) (hx : x ≤ j) (hy : j+1 ≤ y)
    (ha : |a| ≤ 1/8) (hb : |b| ≤ 1/8) :
    2*x-(2*j+1)+a < 0 ∧ 0 < 2*y-(2*j+1)+b := by
  constructor <;> linarith [abs_le.mp ha, abs_le.mp hb]

/-- First part of the span argument in the dual. -/
theorem period (p j l u f : ℝ) (hp : 0 < p)
    (h : 2*l-(2*j+1)*u+f=0)
    (he : 2*l-(2*(j+2*p)+1)*u+f=0) : u = 0 := by
  exact (mul_eq_zero.mp (by linarith : p*u=0)).resolve_left hp.ne'

theorem telescope {I : Type} [Fintype I] [Nonempty I]
    (f : I → ℝ) (l : ℝ) (h : ∀ i, 2*l+f i=0) (hf : ∑ i, f i = 0) : l=0 := by
  have s : ∑ i, (2*l+f i) = 0 := by simp [h]
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
      nsmul_eq_mul, hf, add_zero] at s
  have hp : (0:ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  linarith [(mul_eq_zero.mp s).resolve_left hp.ne']

#print axioms signs
#print axioms kink
#print axioms reverse
#print axioms segment
#print axioms decreasing
#print axioms endpoints
#print axioms period
#print axioms telescope
end DenseCover.Local

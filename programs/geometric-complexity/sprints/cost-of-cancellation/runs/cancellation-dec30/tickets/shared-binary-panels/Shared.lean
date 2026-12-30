import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace SharedPanels

def bit (x : ℝ) : Prop := x = 0 ∨ x = 1

/-- A counter product is certified by a nonnegative quadratic penalty. -/
theorem counter (x y z : ℝ) (hx : bit x) (hy : bit y) (hz : bit z) :
    let p := x*y-2*(x+y)*z+3*z
    (p = 0 ↔ z = x*y) ∧ (p = 0 ∨ 1 ≤ p) := by
  rcases hx with h|h <;> rcases hy with k|k <;> rcases hz with l|l <;>
    norm_num [h,k,l]

/-- A block of a common prefix contributes one sum of two row changes. -/
theorem common {I : Type*} (s : Finset I) (p q a b : I → ℝ) (d : ℝ) :
    d * ((∑ j ∈ s, ((2*p j-1)+(2*q j-1))) -
      ∑ j ∈ s, ((2*a j-1)+(2*b j-1))) =
    ∑ j ∈ s, (2*d*(p j-a j)+2*d*(q j-b j)) := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Three double chains recover one singleton change. -/
theorem recover (x y z : ℝ) : ((x+y)+(x+z)-(y+z))/2 = x := by ring

/-- The product with an unchanged count is the sum of two tested terms. -/
theorem unchanged (x y a b c : ℝ)
    (hx : |x| ≤ a/2) (hy : |y| ≤ a/2) (eq : b*c=x+y) :
    |b*c| ≤ a := by
  rw [eq]
  exact (abs_add_le x y).trans (by linarith)

/-- Summing the cross-price error only charges the local pair defects. -/
theorem localError (a b d e h : ℝ) (hd : |d| ≤ a) (he : |e| ≤ b)
    (hh : |h| ≤ a+b) : |d+e+h| ≤ 2*(a+b) := by
  apply (abs_add_le _ _).trans
  linarith [abs_add_le d e]

/-- Absorbing an arbitrary order discrepancy by a positive validity penalty. -/
theorem absorb (E P f z C M : ℝ) (hE : 0 ≤ E) (hP : 0 ≤ P)
    (hz : |z| ≤ M*E) (hC : M < C) (eq : f = C*E + P + z) :
    0 ≤ f ∧ (f = 0 ↔ E = 0 ∧ P = 0) := by
  have hz' := abs_le.mp hz
  rcases hE.eq_or_lt with h|h
  · have : E = 0 := h.symm
    subst E
    simp only [mul_zero, neg_zero] at hz'
    have : z = 0 := le_antisymm hz'.2 hz'.1
    simpa [eq, this] using hP
  · have p := mul_lt_mul_of_pos_right hC h
    have hf : 0 < f := by linarith
    simp [hf.le, hf.ne', h.ne']

/-- At a wrong transport the guard exceeds the needed payment. -/
theorem separation (d l R A : ℝ) (hl : 0 < l) (hd : l/32 < d)
    (ha : 0 ≤ A) (hr : 32*A < R) : A*l < R*d := by
  have hd' : 0 < d := by linarith
  have hu : l ≤ 32*d := by linarith
  have h := mul_le_mul_of_nonneg_left hu ha
  linarith [mul_lt_mul_of_pos_right hr hd']

/-- In a conic sum the bound survives with the same A, irrespective of
the number of generators. Fix a transported copy and an evaluation point. -/
theorem conicBound {I : Type*} (s : Finset I) (w f l : I → ℝ) (A : ℝ)
    (positive : ∀ i, 0 ≤ w i) (bound : ∀ i, |f i| ≤ A*l i) :
    |∑ i ∈ s, w i*f i| ≤ A*(∑ i ∈ s, w i*l i) := by
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [abs_mul, abs_of_nonneg (positive i), mul_left_comm A]
  exact mul_le_mul_of_nonneg_left (bound i) (positive i)

/-- A selected price and its image cannot both be selected once the
wrong-transport inequality is known in both directions. -/
theorem unique (l r x y : ℝ)
    (left : x ≤ l/32) (right : y ≤ r/32)
    (toRight : l/32 < y) (toLeft : r/32 < x) : False := by
  linarith

/-- One McCormick gate, compared at a target bit. -/
theorem mask (x b y t : ℝ) (ht : bit t)
    (u : y ≤ x) (v : y ≤ b) (l : x+b-1 ≤ y) (h : 0 ≤ y) :
    |y-t*x| ≤ |b-t| := by
  rcases ht with eq|eq <;> subst t
  · simpa [abs_of_nonneg h] using (v.trans (le_abs_self b))
  · rw [one_mul, abs_of_nonpos (sub_nonpos.mpr u)]
    linarith [neg_le_abs (b-1)]

/-- One block pays the true row by adding the mismatch budget to the
sorted payment and the affine discrepancies. -/
theorem blockPayment (o v r d e p q L : ℝ)
    (sorted : r ≤ v) (input : |o-v| ≤ p*d)
    (reports : |e| ≤ q*d) (d0 : 0 ≤ d)
    (budget : p+q ≤ L) :
    0 ≤ o-r+e+L*d := by
  linarith [(abs_le.mp input).1, (abs_le.mp reports).1,
    mul_le_mul_of_nonneg_right budget d0]

#print axioms mask
#print axioms blockPayment
#print axioms conicBound
#print axioms unique
#print axioms counter
#print axioms common
#print axioms recover
#print axioms unchanged
#print axioms localError
#print axioms absorb
#print axioms separation

end SharedPanels

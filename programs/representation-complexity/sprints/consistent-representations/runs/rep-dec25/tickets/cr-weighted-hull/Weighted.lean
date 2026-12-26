import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite part of bound.md. Ordered pairs count each unequal pair twice
and carry twice the diagonal weight. No probabilistic inputs are postulated
as axioms. The conditional product bounds enter as explicit hypotheses. -/
namespace WeightedHull
open Finset

variable {ι : Type*} [DecidableEq ι]
noncomputable section

def folded (U A F : ι → ℝ) (t : ι → ι → ℝ) (b : ℝ) (i j : ι) : ℝ :=
  if i = j then 2*(U i * (A i)^2 - b*(F i)^2)
  else (U i+U j-2*b)*F i*F j - t i j*(F i*F j-A i*A j)

def coeff (U A F : ι → ℝ) (t : ι → ι → ℝ) (i j : ι) : ℝ :=
  if i = j then U i*A i else (t i j-U i)*F j

def net (U A F : ι → ℝ) (t : ι → ι → ℝ) (b : ℝ) (i j : ι) : ℝ :=
  (U i*A i-b*F i)*F j - (F i-A i)*coeff U A F t i j

theorem pair (U A F : ι → ℝ) (t : ι → ι → ℝ) (b : ℝ) (i j : ι)
    (ht : 0 ≤ t i j) (hs : t j i = t i j) (hi : A i ≤ F i) (hj : A j ≤ F j) :
    net U A F t b i j + net U A F t b j i ≤ folded U A F t b i j := by
  by_cases h : i = j
  · subst j
    simp only [net, coeff, folded, if_true]
    exact le_of_eq (by ring)
  · simp only [net, coeff, folded, if_neg h, if_neg (Ne.symm h), hs]
    linarith only [mul_nonneg ht (mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hj))]

theorem finitePayment (I : Finset ι) (U A F : ι → ℝ) (t : ι → ι → ℝ) (b : ℝ)
    (ht : ∀ i ∈ I, ∀ j ∈ I, 0 ≤ t i j)
    (hs : ∀ i ∈ I, ∀ j ∈ I, t j i = t i j)
    (hf : ∀ i ∈ I, A i ≤ F i) (one : ∑ i ∈ I, F i = 1) :
    2 * ((∑ i ∈ I, U i*A i) - b -
      ∑ i ∈ I, (F i-A i) * ∑ j ∈ I, coeff U A F t i j) ≤
      ∑ i ∈ I, ∑ j ∈ I, folded U A F t b i j := by
  have both := sum_le_sum (s := I) (fun i hi =>
    sum_le_sum (s := I) (fun j hj => pair U A F t b i j
      (ht i hi j hj) (hs i hi j hj) (hf i hi) (hf j hj)))
  simp only [sum_add_distrib] at both
  have swap : (∑ i ∈ I, ∑ j ∈ I, net U A F t b j i) =
      ∑ i ∈ I, ∑ j ∈ I, net U A F t b i j := by rw [sum_comm]
  rw [swap, ← two_mul] at both
  have row (i : ι) : (∑ j ∈ I, net U A F t b i j) =
      U i*A i-b*F i - (F i-A i)*∑ j ∈ I, coeff U A F t i j := by
    simp only [net, sum_sub_distrib, ← mul_sum, one, mul_one]
  simp only [row, sum_sub_distrib, ← mul_sum, one, mul_one] at both
  exact both

theorem smallLoss {u e : ℝ} (hs : 3+7/2*e < u)
    (h : u ≤ 15/4-2*e) : e < 3/22 := by linarith

theorem coefficientB {x e : ℝ} (hx : 8*x ≤ 1+7*e) (he : e < 3/22) :
    8*x ≤ 2 := by linarith

theorem coefficientC {x y a d h j f z e : ℝ} (hx : x = a+h) (hy : y = d+j)
    (ha : a ≤ 1/8) (hd : d ≤ 1/2) (hh : 0 ≤ h)
    (sum : h+j ≤ e) (he : e < 3/22) (hf : z ≤ f) :
    4*z+2*x+4*(y-f)-4*(1-x-y) ≤ 2 := by linarith

theorem coefficientJ {a f s : ℝ} (ha : a ≤ f) (hs : s ≤ 2*(1-f)) :
    2*a+s ≤ 2 := by linarith

theorem capPayment {e d : ℝ} (he : 0 ≤ e) (hs : e < 3/22)
    (hd : d ≤ e/4+3*e^2/4) : 2*e ≤ (7/2)*(e-d) := by
  nlinarith only [he, hd, mul_le_mul_of_nonneg_right hs.le he]

theorem absorb {r L s e d h : ℝ} (hr : r ≤ 7/2*d+L*s+h)
    (hl : 0 ≤ L) (hs : s ≤ 1/4) (hp : h ≤ (7/2)*(e-d)) :
    r-7/2*e ≤ L/4 := by
  linarith only [hr, hp, mul_le_mul_of_nonneg_left hs hl]

theorem strictMargin : (3:ℝ)+23/2*(1/156)+1/312 = 3+1/13 := by norm_num

#print axioms pair
#print axioms finitePayment
#print axioms smallLoss
#print axioms coefficientB
#print axioms coefficientC
#print axioms coefficientJ
#print axioms capPayment
#print axioms absorb
#print axioms strictMargin

end
end WeightedHull

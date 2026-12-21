import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ParabolaExtensive
open Finset

theorem sharedInput (a a' b b' y : ℤ)
    (hne : b ≠ b')
    (h : (a+b)^2-(a+b')^2=y)
    (h' : (a'+b)^2-(a'+b')^2=y) : a = a' := by
  have w : (b-b')*(2*(a-a')) = 0 := by nlinarith [h, h']
  have := (mul_eq_zero.mp w).resolve_left (sub_ne_zero.mpr hne)
  linarith

theorem separateSums (c c' e e' D u v : ℤ)
    (h : c+e=u) (g : c+D-e=v)
    (h' : c'+e'=u) (g' : c'+D-e'=v) :
    c=c' ∧ e=e' := by constructor <;> linarith

theorem projectedClasses {ι : Type*} (s : Finset ι) (a b mass : ι → ℝ)
    (F : ℝ) (ha : ∑ i ∈ s, (a i)^2 ≤ 1) (hb : ∑ i ∈ s, (b i)^2 ≤ 1)
    (h : ∀ i ∈ s, mass i ≤ Real.sqrt F * (a i * b i)) :
    ∑ i ∈ s, mass i ≤ Real.sqrt F := by
  have p := sum_mul_sq_le_sq_mul_sq s a b
  have hp : (∑ i ∈ s, (a i)^2) * (∑ i ∈ s, (b i)^2) ≤ (1:ℝ)*1 :=
    mul_le_mul ha hb (sum_nonneg (fun _ _ => sq_nonneg _)) zero_le_one
  have hsum : ∑ i ∈ s, a i * b i ≤ 1 := by nlinarith [p.trans hp]
  calc
    _ ≤ ∑ i ∈ s, Real.sqrt F * (a i * b i) := sum_le_sum h
    _ = Real.sqrt F * ∑ i ∈ s, a i * b i := (mul_sum ..).symm
    _ ≤ Real.sqrt F * 1 := mul_le_mul_of_nonneg_left hsum (Real.sqrt_nonneg F)
    _ = _ := mul_one _

theorem decay :
    (3/4 : ℚ) * ((30+2*2)/32)^2 = 867/1024 ∧ (867/1024:ℚ) < 1 := by
  norm_num

#print axioms sharedInput
#print axioms separateSums
#print axioms projectedClasses
#print axioms decay
end ParabolaExtensive

import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Exact equalities for the exposed edge argument. No realizability or
   independence assumption is made on the real coefficient table. -/
namespace PairedStars
open Finset

/-- Two complementary physical positions and the pin. -/
theorem twin (c a b p ab ap bp : ℝ)
    (h0 : c-p = 0) (h1 : c-p-a+ap = 0) (h2 : c-p-b+bp = 0)
    (h3 : c-a-b+ab = 0) (h4 : c-a-b-p+ab+ap+bp = 0) :
    a+b = c ∧ ab = 0 := by
  constructor <;> linarith

/-- One column of a tight sum. When the positive position is present
    we may insert the negative one instead. -/
theorem column {ι : Type} (T : Finset ι)
    (l plus minus : ι → ℝ) (p q c : ℝ) (hp : p+q=c)
    (pair : ∀ i ∈ T, plus i + minus i = l i)
    (total : ∑ i ∈ T, l i = c)
    (read : (∑ i ∈ T, plus i) = p ∨ (∑ i ∈ T, minus i) = q) :
    (∑ i ∈ T, plus i) = p ∧ (∑ i ∈ T, minus i) = q := by
  have hh : (∑ i ∈ T, plus i) + (∑ i ∈ T, minus i) = c := by
    rw [← sum_add_distrib, sum_congr rfl pair, total]
  rcases read with h | h <;> constructor <;> linarith

/-- The two exact-one families give the original check on a column.
    Row occurrences are distinct, including repeated variables. -/
theorem occurrences {ι κ : Type} (O : Finset ι) (J : Finset κ)
    (x : ι → ℝ) (z : ι → κ → ℝ) (a : ℝ)
    (left : ∀ i ∈ O, a-x i + ∑ j ∈ J, z i j = a)
    (right : ∀ j ∈ J, ∑ i ∈ O, z i j = a) :
    ∑ i ∈ O, x i = (J.card : ℝ)*a := by
  calc
    _ = ∑ i ∈ O, ∑ j ∈ J, z i j := by
      apply sum_congr rfl
      intro i hi
      linarith [left i hi]
    _ = _ := by
      rw [sum_comm, sum_congr rfl right, sum_const, nsmul_eq_mul]

theorem spin (pp pn np nn y u sign : ℝ)
    (col : pp - pn + (np - nn) = y)
    (choice : (sign = 1 ∧ u = pp-pn) ∨ (sign = -1 ∧ u = np-nn)) :
    sign * (pp - pn - np + nn) = 2*u-y := by
  rcases choice with ⟨hs, hu⟩ | ⟨hs, hu⟩ <;> rw [hs, hu] <;> linarith

theorem signed_column {ι : Type} (I : Finset ι)
    (sig x u : ι → ℝ) (b y : ℝ)
    (entry : ∀ i ∈ I, sig i*x i = 2*u i-y)
    (sumU : ∑ i ∈ I, u i = b*y) :
    ∑ i ∈ I, sig i*x i = (2*b-I.card)*y := by
  rw [sum_congr rfl entry, sum_sub_distrib, ← mul_sum, sumU, sum_const, nsmul_eq_mul]
  ring

/-- Zero interaction and zero marginal differences force the mixed
    coefficient itself to be zero when the trace vanishes. -/
theorem recover (pp pn np nn : ℝ)
    (first : pp+pn=0) (second : pp+np=0) (third : np+nn=0)
    (fourth : pp-pn-np+nn=0) : pp = 0 := by linarith

/-- Terms depending on at most one of the two signs cancel. -/
theorem filler (a b c d e pp pn np nn : ℝ) :
    (-pp+a+c-e) - (-pn+a+d-e) - (-np+b+c-e) + (-nn+b+d-e) =
      -(pp-pn-np+nn) := by ring

#print axioms twin
#print axioms column
#print axioms occurrences
#print axioms spin
#print axioms signed_column
#print axioms recover
#print axioms filler
end PairedStars

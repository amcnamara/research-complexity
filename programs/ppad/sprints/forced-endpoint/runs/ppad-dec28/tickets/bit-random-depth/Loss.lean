import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Finite conditional spaces of private-pair choices. Products are
    represented by their moments to keep independence hypotheses explicit. -/
namespace RandomClock
open Finset

variable {Ω I : Type}

theorem centered (o : Finset Ω) (x y : Ω → ℝ) (p q : ℝ)
    (mx : ∑ w ∈ o, x w = o.card*p)
    (my : ∑ w ∈ o, y w = o.card*q)
    (prod : ∑ w ∈ o, x w*y w = o.card*(p*q)) :
    ∑ w ∈ o, (x w-p)*(y w-q) = 0 := by
  simp_rw [show ∀ w, (x w-p)*(y w-q) = x w*y w-x w*q-p*y w+p*q from fun w => by ring]
  rw [sum_add_distrib,sum_sub_distrib,sum_sub_distrib,← sum_mul,← mul_sum,
      prod,mx,my,sum_const,nsmul_eq_mul]
  ring

theorem secondMoment (o : Finset Ω) (s : Finset I) (u : I → Ω → ℝ)
    (small : ∀ i ∈ s, ∀ w ∈ o, (u i w)^2 ≤ 1)
    (indep : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∑ w ∈ o, u i w*u j w = 0) :
    ∑ w ∈ o, (∑ i ∈ s, u i w)^2 ≤ (s.card : ℝ)*o.card := by
  classical
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s, ∑ w ∈ o, u i w*u j w := by
      simp_rw [sq,sum_mul,mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
    _ ≤ ∑ _i ∈ s, (o.card : ℝ) := by
      apply sum_le_sum
      intro i hi
      rw [sum_eq_single_of_mem i hi (fun j hj ne => indep i hi j hj ne.symm)]
      have h := sum_le_sum (s := o) (f := fun w => (u i w)^2)
        (g := fun _ => (1 : ℝ)) (small i hi)
      simpa [sq] using h
    _ = _ := by simp

/-- With Z surviving rows, the fraction dropping below Z/18 is at most
    324/Z. No independence between branches or between stages is needed. -/
theorem oneLoss (o : Finset Ω) (s : Finset I) (z : ℝ) (size : z = s.card)
    (pos : 0 < z) (x : I → Ω → ℝ) (p : I → ℝ)
    (rangeX : ∀ i ∈ s, ∀ w ∈ o, x i w = 0 ∨ x i w = 1)
    (chance : ∀ i ∈ s, 1/9 ≤ p i ∧ p i ≤ 1)
    (mean : ∀ i ∈ s, ∑ w ∈ o, x i w = o.card*p i)
    (prod : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∑ w ∈ o, x i w*x j w = o.card*(p i*p j)) :
    (∑ w ∈ o, if (∑ i ∈ s, x i w) < z/18 then z else 0) ≤ 324*(o.card : ℝ) := by
  let u := fun i w => x i w-p i
  have bounds : ∀ i ∈ s, ∀ w ∈ o, (u i w)^2 ≤ 1 := by
    intro i hi w hw
    have h := chance i hi
    dsimp only [u]
    rcases rangeX i hi w hw with e | e <;> rw [e] <;> nlinarith
  have uncorrelated : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∑ w ∈ o, u i w*u j w = 0 :=
    fun i hi j hj ne => centered o _ _ _ _ (mean i hi) (mean j hj) (prod i hi j hj ne)
  have moment := secondMoment o s u bounds uncorrelated
  rw [← size] at moment
  have avg : z/9 ≤ ∑ i ∈ s, p i := by
    have h := sum_le_sum (s := s) (f := fun _ => (1/9 : ℝ)) (g := p)
      (fun i hi => (chance i hi).1)
    rw [sum_const,nsmul_eq_mul,← size] at h
    linarith
  apply le_of_mul_le_mul_left _ pos
  rw [mul_sum]
  calc
    _ ≤ ∑ w ∈ o, 324*(∑ i ∈ s, u i w)^2 := by
      apply sum_le_sum
      intro w _
      split
      · dsimp only [u]
        rw [sum_sub_distrib]
        have h : z ≤ 18*((∑ i ∈ s, p i) - ∑ i ∈ s, x i w) := by linarith
        have m := mul_self_le_mul_self pos.le h
        nlinarith
      · rw [mul_zero]
        positivity
    _ = 324*∑ w ∈ o, (∑ i ∈ s, u i w)^2 := (mul_sum _ _ _).symm
    _ ≤ 324*(z*(o.card : ℝ)) := mul_le_mul_of_nonneg_left moment (by norm_num)
    _ = _ := by ring

#print axioms centered
#print axioms secondMoment
#print axioms oneLoss
end RandomClock

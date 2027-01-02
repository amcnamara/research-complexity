import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace CanonicalCarrier

/-- At a single data bit the product axes all vanish. Mixed weight
    can come only from one of the two active kinds of mask. -/
theorem control (a u v d : ℤ)
    (hu : 1 ≤ a+u ∧ a+u ≤ 2) (hv : 1 ≤ a+v ∧ a+v ≤ 2)
    (hb : 1 ≤ a+u+v ∧ a+u+v ≤ 2)
    (hx : 1 ≤ a+u+d ∧ a+u+d ≤ 2)
    (hy : 1 ≤ a+v+d ∧ a+v+d ≤ 2) :
    0 ≤ a ∧ a ≤ 3 ∧
    (u*d = 0 ∨ (u*d = 1 ∧ ((a = 0 ∧ u = 1 ∧ d = 1) ∨
                           (a = 3 ∧ u = -1 ∧ v = -1 ∧ d = -1)))) := by
  have h : (u = 0 ∨ d = 0) ∨
      ((a = 0 ∧ u = 1 ∧ d = 1) ∨ (a = 3 ∧ u = -1 ∧ v = -1 ∧ d = -1)) := by
    omega
  refine ⟨by omega, by omega, ?_⟩
  rcases h with (rfl | rfl) | h
  · left; simp
  · left; simp
  · refine Or.inr ⟨?_, h⟩
    rcases h with ⟨_, rfl, rfl⟩ | ⟨_, rfl, _, rfl⟩ <;> decide

/-- Even after the pair substitution, two mixed units force a
    unit of pair mass. The last two hypotheses are counts on
    unconstrained words with the pair bit on alone or off. -/
theorem pair (a u v i j b : ℤ)
    (hi : (a = 0 ∧ u = 1 ∧ i = 1) ∨
          (a = 3 ∧ u = -1 ∧ v = -1 ∧ i = -1))
    (hj : (a = 0 ∧ u = 1 ∧ j = 1) ∨
          (a = 3 ∧ u = -1 ∧ v = -1 ∧ j = -1))
    (hon : 0 ≤ a+b) (hoff : 0 ≤ a+u+v+i+j) :
    3 ≤ a+u+i+j+b := by omega

/-- Variance and all excess pair mass vanish simultaneously.
    The input mass w is zero for atoms inactive at the origin.
    p is the actual weighted sum over pairs, including inactive atoms. -/
theorem rigidity {ι : Type*} (I : Finset ι) (w j p : ι → ℝ)
    (R M : ℝ) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hp : ∀ i ∈ I, w i*j i*(j i-1) ≤ 2*p i)
    (h0 : ∑ i ∈ I, w i = M)
    (h1 : ∑ i ∈ I, w i*j i = R*M)
    (h2 : ∑ i ∈ I, 2*p i = R*(R-1)*M) :
    ∀ i ∈ I, (w i = 0 ∨ j i = R) ∧ w i*j i*(j i-1) = 2*p i := by
  let f := fun i => w i*(j i-R)^2 + (2*p i-w i*j i*(j i-1))
  have h : ∀ i ∈ I, 0 ≤ f i := fun i hi =>
    add_nonneg (mul_nonneg (hw i hi) (sq_nonneg _)) (sub_nonneg.mpr (hp i hi))
  have hz : ∑ i ∈ I, f i = 0 := by
    calc
      _ = ∑ i ∈ I, (2*p i+(1-2*R)*(w i*j i)+R^2*w i) :=
        sum_congr rfl (fun i _ => by dsimp [f]; ring)
      _ = 0 := by
        rw [sum_add_distrib, sum_add_distrib, h2, ← mul_sum, ← mul_sum, h1, h0]
        ring
  intro i hi
  have bound := single_le_sum h hi
  rw [hz] at bound
  dsimp [f] at bound
  have hsq := mul_nonneg (hw i hi) (sq_nonneg (j i-R))
  have z : w i * (j i-R)^2 = 0 := by linarith [hp i hi]
  constructor
  · rcases mul_eq_zero.mp z with hw' | hj
    · exact Or.inl hw'
    · right
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp hj)
  · linarith [hp i hi]

/-- The star block realizes the variable slope without any addition
    within a digit block. The constant part is common after summation. -/
theorem star (R S c l t : ℝ) (h : (S-1)*l = 1) :
    (S-1)*(R^2*(c-l*(1-t))+R*(c-l*t)) =
      R*(R-1)*t + (S-1)*(R^2+R)*c-R^2 := by
  have he : (S-1)*(R^2*(c-l*(1-t))+R*(c-l*t)) =
      (S-1)*(R^2+R)*c+((S-1)*l)*(R*(R-1)*t-R^2) := by ring
  rw [he,h]
  ring

#print axioms control
#print axioms pair
#print axioms rigidity
#print axioms star
end CanonicalCarrier

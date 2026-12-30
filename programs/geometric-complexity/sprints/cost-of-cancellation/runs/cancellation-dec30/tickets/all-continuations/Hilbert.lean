import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace AllContinuations
open Finset

/-- The local square rule, for the passed coefficient, including
    either of the two possible bit resolutions at a tie. -/
theorem square (z a : ℝ) (h : z = 0 ∨ z = a) : z^2 = z*a := by
  rcases h with rfl|rfl <;> ring

/-- For an edge use C²=(θᵢ+θⱼ-1)². A single times a flag uses
    the product rule times the single, including the zero case. -/
theorem pair (x y c p q : ℝ) (xx : x^2 = p) (yy : y^2 = q)
    (pp : p^2 = p) (qq : q^2 = q) (edge : c^2 = (p+q-1)^2)
    (hit : x = 0 ∨ c = x*y) :
    p*q = (c^2-1+x^2+y^2)/2 ∧ p*y = x*c := by
  constructor
  · rw [edge, xx, yy]
    linarith
  · rw [← xx]
    rcases hit with rfl | rfl <;> ring

/-- Flipping one unmatched sign proves orthogonality on the finite cube. -/
theorem orthogonal {Ω : Type} [Fintype Ω] (f g : Ω → ℝ) (flip : Equiv.Perm Ω)
    (neg : ∀ x, f (flip x)*g (flip x) = -(f x * g x)) :
    ∑ x, f x * g x = 0 := by
  have h := Equiv.sum_comp flip (fun x => f x*g x)
  simp only [neg, sum_neg_distrib] at h
  linarith

/-- Each signed average on the chosen stratum kills every later
    column and all other columns of that stratum. Earlier columns
    can have arbitrary readings. -/
theorem triangular {ι V : Type} [Fintype ι] [AddCommGroup V] [Module ℝ V]
    (v : ι → V) (size : ι → ℕ) (read : ι → V →ₗ[ℝ] ℝ)
    (own : ∀ i, read i (v i) = 1)
    (off : ∀ i j, i ≠ j → size i ≤ size j → read i (v j) = 0) :
    LinearIndependent ℝ v := by
  classical
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  by_contra bad
  let s := univ.filter fun j => c j ≠ 0
  have si : i ∈ s := mem_filter.mpr ⟨mem_univ _, bad⟩
  obtain ⟨a, ha, small⟩ := exists_min_image s size ⟨i, si⟩
  have nz := (mem_filter.mp ha).2
  have z := congrArg (read a) h
  simp only [map_sum, map_smul, smul_eq_mul, map_zero] at z
  rw [sum_eq_single a, own, mul_one] at z
  · exact nz z
  · intro j _ ne
    by_cases hj : c j = 0
    · rw [hj, zero_mul]
    · rw [off a j ne.symm (small j (mem_filter.mpr ⟨mem_univ _, hj⟩)), mul_zero]
  · simp

/-- Exact separation for the two rational enclosures. -/
theorem separation :
    let z : ℝ := 1/10*(1-1/10+1/200-1/6000+1/240000-1/12000000)
    let u : ℝ := 1023/10000
    1+u+u^2/2+u^3/6+u^4/24+u^5/120+2*u^6/720 + 1/20000 <
      1+z+2*z^2+7*z^3/6+2*z^4/3 := by
  norm_num

#print axioms square
#print axioms pair
#print axioms orthogonal
#print axioms triangular
#print axioms separation
end AllContinuations

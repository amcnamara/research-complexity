import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CopyGroups

/-- Empty and singleton mask equalities with a common column force two
    scaled row values to agree, including at selector weight zero. -/
theorem copies (v v' x x' s y : ℝ) (empty : v = 0) (empty' : v' = 0)
    (singleton : v = x+y-s) (singleton' : v' = x'+y-s) :
    x = x' ∧ y = s-x := by constructor <;> linarith

/-- The fixed coordinates of the right bank record a linear combination
    of all the scaled left copies. -/
theorem entries {I J : Type*} [Fintype I] [Fintype J]
    (u : I → ℝ) (d : J → ℝ) (c : I → J → ℝ) (x : J → ℝ)
    (eq : ∀ j, x j = ∑ i, u i * c i j) :
    ∑ j, d j * x j = ∑ i, ∑ j, c i j * (u i * d j) := by
  simp_rw [eq, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Each new group separates the labels after killing the complete images
    of all earlier groups. Hence a dependence in the original quotient
    forces every coefficient, including every selector change, to vanish. -/
theorem triangular {n : ℕ} {J E F : Type*} [Fintype J]
    [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
    (v : Fin n → J → E) (P : Fin n → E →ₗ[ℝ] F)
    (kill : ∀ i h, h < i → ∀ j, P i (v h j) = 0)
    (indep : ∀ i, LinearIndependent ℝ (fun j => P i (v i j)))
    (c : Fin n → J → ℝ) (dep : ∑ i, ∑ j, c i j • v i j = 0) :
    ∀ i j, c i j = 0 := by
  classical
  by_contra! contra
  let S := Finset.univ.filter (fun i => ∃ j, c i j ≠ 0)
  obtain ⟨i,j,hij⟩ := contra
  have sn : S.Nonempty := ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, j, hij⟩⟩
  let a := S.max' sn
  obtain ⟨j₀,hj₀⟩ := (Finset.mem_filter.mp (S.max'_mem sn)).2
  have e := congrArg (P a) dep
  simp only [map_sum, map_smul, map_zero] at e
  rw [Finset.sum_eq_single a] at e
  · exact hj₀ ((Fintype.linearIndependent_iff.mp (indep a)) (c a) e j₀)
  · intro h _ hn
    apply Finset.sum_eq_zero
    intro b _
    by_cases zero : c h b = 0
    · simp [zero]
    have le : h ≤ a := Finset.le_max' S h
      (Finset.mem_filter.mpr ⟨Finset.mem_univ _, b, zero⟩)
    rw [kill a h (lt_of_le_of_ne le hn) b, smul_zero]
  · simp

/-- Mixed projection with extra nonmixed parameters and dropped columns. -/
theorem quotientBudget (m k r w q : ℝ) (hm : 1 ≤ m) (hk : 0 ≤ k)
    (hr : 2*r ≤ k) (hw : w ≤ m*m - 64*m*k)
    (hq : m*(m-2*r) ≤ q + w + (2*m+1)*k) : 60*m*k ≤ q := by
  nlinarith only [hw, hq, mul_nonneg (sub_nonneg.mpr hm) hk,
    mul_le_mul_of_nonneg_left hr (show 0 ≤ m by linarith)]

/-- The average number discarded can be strictly below half despite
    allowing a constant failure probability for each group. -/
theorem prune (r discarded retained : ℕ)
    (total : retained + discarded = 4*r+2) (loss : 2*discarded ≤ 4*r+2) :
    2*r+1 ≤ retained := by omega

#print axioms copies
#print axioms entries
#print axioms triangular
#print axioms quotientBudget
#print axioms prune
end CopyGroups

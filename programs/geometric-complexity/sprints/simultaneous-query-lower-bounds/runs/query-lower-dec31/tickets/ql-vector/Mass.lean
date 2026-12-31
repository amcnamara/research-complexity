import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Common probability estimate for edge activations and for their flips.
   Specialize avg to uniform expectation on the sign cube. -/
namespace BlockMass

open Finset

variable {I X : Type*} [Fintype I]

theorem unionMass [DecidableEq I] (avg : (X → ℚ) →ₗ[ℚ] ℚ)
    (mono : Monotone avg) (a : I → X → ℚ) (hit : X → ℚ)
    (mark : ∀ x, hit x = 1 ∨ (hit x = 0 ∧ (∑ i, a i x) = 0))
    (overlap : ∀ i j, avg (a i * a j) ≤
      (if i = j then avg (a i) else 0) + 4 * avg (a i) * avg (a j))
    (M : ℚ) (hm : M = ∑ i, avg (a i)) (pos : 0 ≤ M) :
    M ≤ avg hit * (1 + 4*M) := by
  let n := ∑ i, a i
  have mass : avg n = M := by simp [n, hm]
  have moment : avg (n*n) ≤ M + 4*M*M := by
    calc
      _ = ∑ i, ∑ j, avg (a i * a j) := by
        simp [n, sum_mul, mul_sum, map_sum]
        exact sum_comm
      _ ≤ ∑ i, ∑ j, ((if i = j then avg (a i) else 0) + 4 * avg (a i) * avg (a j)) :=
        sum_le_sum fun i _ => sum_le_sum fun j _ => overlap i j
      _ = M + 4*M*M := by
        simp only [sum_add_distrib, sum_ite_eq, mem_univ, if_true, ← mul_sum, ← sum_mul, ← hm]
  let t := 1 + 4*M
  have point : (2*t) • n ≤ (t*t) • hit + n*n := by
    intro x
    simp only [Pi.smul_apply, smul_eq_mul, Pi.add_apply, Pi.mul_apply]
    rcases mark x with yes | ⟨no, z⟩
    · rw [yes]
      nlinarith [sq_nonneg (t - n x)]
    · have hn : n x = 0 := by simpa [n, Finset.sum_apply] using z
      simp [no, hn]
  have bound := mono point
  simp only [map_add, map_smul, smul_eq_mul, mass] at bound
  apply le_of_mul_le_mul_right _ (show 0 < t by dsimp [t]; positivity)
  change M * t ≤ avg hit * t * t
  dsimp [t] at *
  linarith

/-- A coordinate's flip mass, given union probability at most 2p. -/
theorem flipBound (p m h : ℚ) (hp : 0 ≤ p) (small : 64*p ≤ 1) (hm : 0 ≤ m)
    (unionBound : m ≤ h*(1+4*m)) (activity : h ≤ 2*p) : m ≤ 3*p := by
  have bound := unionBound.trans (mul_le_mul_of_nonneg_right activity (by positivity))
  nlinarith [mul_le_mul_of_nonneg_right small hm]

/-- Sum the flip charges, charge cancellation to at least u active edges,
    and apply the union estimate again. All masses are normalized. -/
theorem sparse {J : Type*} [Fintype J] (p M h d N c : ℚ) (m : J → ℚ)
    (hp : 0 ≤ p) (small : 64*p ≤ 1) (rare : d*p ≤ 1)
    (hM : 0 ≤ M) (hu : 0 < (Fintype.card J : ℚ))
    (flip : ∀ v, m v ≤ 3*p) (path : M ≤ ∑ v, m v)
    (cancel : (Fintype.card J : ℚ) * h ≤ Fintype.card J * p + M)
    (unionBound : M ≤ h*(1+4*M))
    (hN : 0 ≤ N) (budget : 8*N ≤ Fintype.card J * d)
    (atoms : c ≤ N*M) :
    M ≤ 6*p ∧ c < Fintype.card J := by
  have total : M ≤ (Fintype.card J : ℚ) * (3*p) := by
    exact path.trans (by simpa using sum_le_sum (s := univ) (fun v _ => flip v))
  have covered : h ≤ 4*p := by
    apply le_of_mul_le_mul_left _ hu
    linarith
  have tight : M ≤ 6*p := by
    have bound := unionBound.trans (mul_le_mul_of_nonneg_right covered (by positivity))
    nlinarith [mul_le_mul_of_nonneg_right small hM]
  refine ⟨tight, ?_⟩
  linarith [mul_le_mul_of_nonneg_left tight hN, mul_le_mul_of_nonneg_right budget hp,
    mul_le_mul_of_nonneg_left rare hu.le]

#print axioms unionMass
#print axioms flipBound
#print axioms sparse

end BlockMass

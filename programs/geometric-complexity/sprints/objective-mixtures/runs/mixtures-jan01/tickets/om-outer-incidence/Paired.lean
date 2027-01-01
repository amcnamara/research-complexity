import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedContact

/-- Left projection fixes the change and right projection annihilates it. -/
theorem trace {I : Type*} [Fintype I] (P M : I → I → ℝ)
    (hL : ∀ i, ∑ j, P i j * M j i = M i i)
    (hR : ∀ i, ∑ j, M i j * P j i = 0) :
    ∑ i, M i i = 0 := by
  calc
    _ = ∑ i, ∑ j, P i j * M j i :=
      Finset.sum_congr rfl fun i _ => (hL i).symm
    _ = ∑ i, ∑ j, M i j * P j i := by
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => mul_comm _ _
    _ = 0 := Finset.sum_eq_zero fun i _ => hR i

theorem replace {I : Type*} [Fintype I] (P M : I → I → ℝ) (u s : I → ℝ)
    (hL : ∀ i, ∑ j, P i j * (M j i-u j*s i) = M i i-u i*s i)
    (hR : ∀ i, ∑ j, (M i j-u i*s j) * P j i = 0) :
    ∑ i, M i i = ∑ i, u i*s i := by
  have h := trace P (fun i j => M i j-u i*s j) hL hR
  rw [Finset.sum_sub_distrib, sub_eq_zero] at h
  exact h

theorem rankOne {I J : Type*} [Fintype I] [Fintype J]
    (a u : I → ℝ) (b v : J → ℝ) :
    (∑ i, ∑ j, (a i * b j) * (u i * v j)) =
       (∑ i, a i*u i) * ∑ j, b j*v j := by
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun _ _ => ?_
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => by ring

/-- A separated positive block cannot pay for any negative reading. -/
theorem retain {L R L' R' ε : ℝ} (h : L+L'=0) (h' : R+R'= -ε)
    (hl : 0 ≤ L) (hl' : 0 ≤ L') (hp : L=0 → 0 ≤ R) :
    L'=0 ∧ R' ≤ -ε := by
  have hz : L = 0 := by linarith
  exact ⟨by linarith, by linarith [hp hz]⟩

theorem covered {I : Type*} [Fintype I] (g : I → ℝ)
    (h : ∀ i, 0 ≤ g i) (x ε : ℝ) (hx : 0 ≤ x) (he : ε < 1)
    (j : I) (hj : g j = x) :
    0 ≤ (∑ i, g i) - ε*x ∧ (x > 0 → 0 < (∑ i, g i) - ε*x) := by
  have hb := Finset.single_le_sum (f := g) (fun i _ => h i) (Finset.mem_univ j)
  rw [hj] at hb
  exact ⟨by nlinarith, fun hx' => by nlinarith⟩

theorem tilt (r : ℝ) (h : 2 < r) : 2/(r-1)-2 < 0 := by
  have hh : 0 < r-1 := by linarith
  exact sub_neg.mpr ((div_lt_iff₀ hh).mpr (by linarith))

#print axioms trace
#print axioms replace
#print axioms rankOne
#print axioms retain
#print axioms covered
#print axioms tilt
end PairedContact

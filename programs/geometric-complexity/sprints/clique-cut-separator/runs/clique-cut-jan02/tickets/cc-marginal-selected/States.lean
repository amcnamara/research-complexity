import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RigidStates

/-- At a state of known mass, the mass of a binary label is either all
    or nothing. A matching nonnegative decomposition pins every bit. -/
theorem pinned {I : Type*} [Fintype I] (m u : I → ℝ) (x : ℝ)
    (hm : ∀ i, 0 < m i) (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, u i ≤ 1)
    (hx : x = 0 ∨ x = 1)
    (ht : ∑ i, m i * u i = (∑ i, m i) * x) (i : I) : u i = x := by
  rcases hx with h | h
  · rw [h, mul_zero] at ht
    have hg := Finset.single_le_sum (f := fun k => m k * u k)
      (fun k _ => mul_nonneg (hm k).le (hu k)) (Finset.mem_univ i)
    rw [ht] at hg
    exact (le_antisymm (nonpos_of_mul_nonpos_right hg (hm i)) (hu i)).trans h.symm
  · rw [h, mul_one] at ht
    have hg := Finset.single_le_sum (f := fun k => m k - m k * u k)
      (fun k _ => sub_nonneg.mpr (mul_le_of_le_one_right (hm k).le (hv k)))
      (Finset.mem_univ i)
    rw [Finset.sum_sub_distrib, ht, sub_self] at hg
    rw [h]
    have ht0 : m i * (1-u i) ≤ 0 := by simpa only [mul_sub, mul_one] using hg
    exact le_antisymm (hv i) (sub_nonpos.mp (nonpos_of_mul_nonpos_right ht0 (hm i)))

/-- Inverting all products of two families of characters at a single state. -/
theorem recover {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
    (q : I → J → ℝ) (a : I) (b : J) (k : ℝ)
    (h : (∑ i, ∑ j, q i j * ((if i = a then 1 else 0) * (if j = b then 1 else 0))) = k) :
    q a b = k := by
  rw [Finset.sum_eq_single a] at h
  · rw [Finset.sum_eq_single b] at h
    · simpa using h
    · intro j _ hj
      simp [hj]
    · simp
  · intro i _ hi
    simp [hi]
  · simp

/-- Averaging all translations restores the mass of a single assigned color. -/
theorem translate {I : Type*} [Fintype I] [DecidableEq I]
    (e : I ≃ I) (a : I) (w : ℝ) :
    (∑ i, if e i = a then w else 0) = w := by
  rw [Finset.sum_eq_single (e.symm a)]
  · simp
  · intro i _ hi
    exact if_neg (fun h => hi (e.eq_symm_apply.mpr h))
  · simp

#print axioms pinned
#print axioms recover
#print axioms translate

end RigidStates

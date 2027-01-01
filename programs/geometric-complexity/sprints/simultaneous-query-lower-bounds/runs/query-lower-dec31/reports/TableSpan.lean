import Mathlib.NumberTheory.Bertrand
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- The orders compare output groups. Several pivots may be in one group. -/
namespace TableSpan
open Finset
open scoped Classical

theorem primeForTable (q u : ℕ) (pos : 0 < q) (size : q ≤ u^2) (hu : 2 ≤ u) :
    ∃ p, Nat.Prime p ∧ q < p ∧ p ≤ u^4 := by
  obtain ⟨p, hp, big, small⟩ := Nat.exists_prime_lt_and_le_two_mul q pos.ne'
  refine ⟨p, hp, big, small.trans ?_⟩
  have h2 : 2 ≤ u^2 := by nlinarith
  calc
    _ ≤ u^2 * u^2 := Nat.mul_le_mul h2 size
    _ = u^4 := by ring

/-- When reading the pivot column of a row, all other selected rows
in the same or a later group are zero there. Earlier rows can spill. -/
theorem ordered {I L : Type*} [Fintype I] (row : I → L → ℝ)
    (pivot : I → L) (group : I → ℕ)
    (one : ∀ i, row i (pivot i) = 1)
    (off : ∀ i j, i ≠ j → group i ≤ group j → row j (pivot i) = 0) :
    LinearIndependent ℝ row := by
  apply Fintype.linearIndependent_iff.mpr
  intro c hc
  by_contra! bad
  obtain ⟨k, hk⟩ := bad
  let T := univ.filter fun i => c i ≠ 0
  obtain ⟨i, hi, least⟩ := exists_min_image T group
    ⟨k, mem_filter.mpr ⟨mem_univ _, hk⟩⟩
  have h := congrFun hc (pivot i)
  rw [sum_apply, sum_eq_single i] at h
  · simp only [Pi.smul_apply, smul_eq_mul, one, mul_one, Pi.zero_apply] at h
    exact (mem_filter.mp hi).2 h
  · intro j hj ne
    by_cases z : c j = 0
    · simp [z]
    · have ge := least j (mem_filter.mpr ⟨hj, z⟩)
      simp [off i j ne.symm ge]
  · simp

/-- An evaluation using fewer than u distinct table entries must
use the requested entry, and every coefficient is forced. Here the
independence premise is for the short list plus that entry. -/
theorem uniqueShort {Z D : Type*} [Fintype Z] [AddCommGroup D] [Module ℝ D]
    (a : Z → D) (free : LinearIndependent ℝ a)
    (target : Z) (c : Z → ℝ) (b : ℝ)
    (eq : ∑ i, c i • a i = b • a target) :
    ∀ i, c i = if i = target then b else 0 := by
  have diff : ∑ i, (c i - (if i = target then b else 0)) • a i = (0 : D) := by
    simp only [sub_smul, sum_sub_distrib, eq]
    rw [sum_eq_single target]
    · simp
    · intro i _ ne
      simp [ne]
    · simp
  intro i
  exact sub_eq_zero.mp (Fintype.linearIndependent_iff.mp free _ diff i)

/-- If the u labels of a group are independent then a cancellation
in another output cannot use a nonzero coefficient on any of them. -/
theorem noSpill {Z D : Type*} [Fintype Z] [AddCommGroup D] [Module ℝ D]
    (a : Z → D) (free : LinearIndependent ℝ a)
    (c : Z → ℝ) (eq : ∑ i, c i • a i = (0 : D)) :
    ∀ i, c i = 0 :=
  Fintype.linearIndependent_iff.mp free _ eq

theorem twoLarge (u b m : ℕ) (hu : 3 ≤ u)
    (price : u + b * (u-1) ≤ m) (cap : m + 2 ≤ 3*u) :
    b ≤ 1 ∨ (b = 2 ∧ m + 2 = 3*u) := by
  by_cases h : b ≤ 1
  · exact Or.inl h
  right
  have h2 := Nat.mul_le_mul_right (u-1) (show 2 ≤ b by omega)
  constructor
  · by_contra bad
    have h3 := Nat.mul_le_mul_right (u-1) (show 3 ≤ b by omega)
    omega
  · omega

/-- Count the pivot rows witnessed by the two opposite orders. -/
theorem halves {Z : Type*} [Fintype Z] (u r : ℕ) (up down : Z → ℕ)
    (per : ∀ z, u - 1 ≤ up z + down z)
    (a : ∑ z, up z ≤ r) (b : ∑ z, down z ≤ r) :
    Fintype.card Z * (u - 1) ≤ 2*r := by
  have h := sum_le_sum (s := univ) fun z _ => per z
  rw [sum_const, card_univ, smul_eq_mul, sum_add_distrib] at h
  omega

/-- The two rows of a pair agree after passage to the quotient by
the common anchor labels. The two corrections are anchor combinations. -/
theorem pair {D : Type*} [AddCommGroup D] (p q c d : D) :
    (p + (q - c)) - (q + (p - d)) = d - c := by abel

#print axioms primeForTable
#print axioms ordered
#print axioms uniqueShort
#print axioms noSpill
#print axioms twoLarge
#print axioms halves
#print axioms pair

end TableSpan

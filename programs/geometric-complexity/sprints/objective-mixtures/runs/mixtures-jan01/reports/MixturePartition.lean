import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MixturePartition
open Finset
open scoped Classical

/-- On an assigned column the quotient erases all labels outside it. -/
theorem erase {I C D : Type*} [DecidableEq I] [AddCommMonoid C] [AddCommMonoid D]
    (a w : Finset I) (v : I → C) (π : C →+ D)
    (outside : ∀ i, i ∉ w → π (v i) = 0) :
    π (∑ i ∈ a, v i) = ∑ i ∈ a ∩ w, π (v i) := by
  rw [map_sum]
  symm
  refine sum_subset inter_subset_left ?_
  intro x ha hx
  exact outside x (fun hw => hx (mem_inter.mpr ⟨ha,hw⟩))

/-- It suffices to test singletons and pairs in the quotient. -/
theorem short {I D : Type*} [DecidableEq I] [AddCommMonoid D]
    (a w : Finset I) (u : I → D)
    (one : ∀ i ∈ w, u i ≠ 0)
    (two : ∀ i ∈ w, ∀ j ∈ w, i ≠ j → u i + u j ≠ 0)
    (size : (a ∩ w).card ≤ 2) :
    (∑ i ∈ a ∩ w, u i) = 0 ↔ a ∩ w = ∅ := by
  constructor
  · intro eq
    have h : (a ∩ w).card = 0 ∨ (a ∩ w).card = 1 ∨ (a ∩ w).card = 2 := by omega
    rcases h with h|h|h
    · exact card_eq_zero.mp h
    · obtain ⟨i, hi⟩ := card_eq_one.mp h
      have wi : i ∈ w := (mem_inter.mp (show i ∈ a ∩ w by simp [hi])).2
      rw [hi, sum_singleton] at eq
      exact (one i wi eq).elim
    · obtain ⟨i,j,ij,hij⟩ := card_eq_two.mp h
      have wi : i ∈ w := (mem_inter.mp (show i ∈ a ∩ w by simp [hij])).2
      have wj : j ∈ w := (mem_inter.mp (show j ∈ a ∩ w by simp [hij])).2
      rw [hij, sum_pair ij] at eq
      exact (two i wi j wj ij eq).elim
  · intro e
    rw [e,sum_empty]

/-- The two-hit test needs only distinct images in an elementary abelian group. -/
theorem pair {D : Type*} [AddCommGroup D] (twice : ∀ x : D, x+x=0)
    {x y : D} (diff : x ≠ y) : x+y ≠ 0 := by
  intro eq
  exact diff (add_right_cancel (eq.trans (twice y).symm))

/-- Each column uses one block and each row uses one colour in that block.
The entire completed matrix has integer entries at most one. -/
theorem tile {B C X Y : Type*} [Fintype B] [Fintype C]
    [DecidableEq B] [DecidableEq C] (block : Y → B)
    (colour : B → X → C) (keep : B → C → Y → Prop)
    (x : X) (y : Y) :
    (∑ b : B, ∑ c : C, (if colour b x = c then 1 else 0 : ℕ) *
      (if block y = b ∧ keep b c y then 1 else 0 : ℕ)) =
        if keep (block y) (colour (block y) x) y then 1 else 0 := by
  have inner (b : B) :
      (∑ c : C, (if colour b x = c then 1 else 0 : ℕ) *
      (if block y = b ∧ keep b c y then 1 else 0 : ℕ)) =
      if block y = b then (if keep b (colour b x) y then 1 else 0 : ℕ) else 0 := by
    rw [sum_eq_single (colour b x)]
    · by_cases h : block y = b <;> simp [h]
    · intro c _ hc
      simp [Ne.symm hc]
    · simp
  simp_rw [inner]
  simp

/-- The shell sum pays for the independent choices of retained positions. -/
theorem doubling (m : ℕ) (e : ℝ) (he : e = (3/2:ℝ)^m) :
    (e + 2*e)/2 = (3/2:ℝ)^(m+1) := by
  rw [he, pow_succ]
  ring

/-- The probability mass of any off-diagonal coincidence is bounded by 1/2. -/
theorem collisions (q d w : ℝ) (hq : 0 ≤ q) (hw : 0 < w)
    (cap : 2 * (1+q)^2 * d ≤ w) (hd : 0 ≤ d) :
    (q + q*(q-1)/2) * d / w ≤ 1/2 := by
  rw [div_le_iff₀ hw]
  have p : 0 ≤ (2 + 3*q + q^2) * d :=
    mul_nonneg (by nlinarith [sq_nonneg q]) hd
  nlinarith

theorem square (j : ℝ) :
    (1-j)^2 = (j-1)*(j-2)/2 + j*(j-1)/2 := by ring

theorem half (a b : ℕ) (h : a ≤ b) :
    (2:ℝ)^a ≤ (3/2:ℝ)^(a+b) := by
  calc
    _ ≤ ((3/2:ℝ)^2)^a := pow_le_pow_left₀ (by norm_num) (by norm_num) _
    _ = (3/2:ℝ)^(2*a) := (pow_mul _ _ _).symm
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) (by omega)

#print axioms erase
#print axioms short
#print axioms pair
#print axioms tile
#print axioms doubling
#print axioms collisions
#print axioms square
#print axioms half
end MixturePartition

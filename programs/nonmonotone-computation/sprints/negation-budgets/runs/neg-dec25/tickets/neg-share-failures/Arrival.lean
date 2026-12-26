import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.Group.End
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity

/-! Harmonic charging for a choice which is allowed to depend on the
whole active set. For fixed block data a protected success has a chosen
block. Nested protected successes must choose the same block, even
when some of the intermediate sets failed. -/
noncomputable section
namespace Arrival
open Finset
open scoped Classical

variable {V : Type*} [LinearOrder V] [Fintype V]
abbrev Order (V : Type*) := Equiv.Perm V
def initial (j : V) := univ.filter (fun i => i ≤ j)
def active (π : Order V) (j : V) := (initial j).image π

@[simp] theorem initial_mem {i j : V} : i ∈ initial j ↔ i ≤ j := by simp [initial]

theorem nested (π : Order V) {i j : V} (h : i ≤ j) :
    active π i ⊆ active π j := by
  apply image_mono
  exact fun _ hx => initial_mem.mpr ((initial_mem.mp hx).trans h)

theorem swap_initial (π : Order V) {i j : V} (h : i ≤ j) :
    active (π * Equiv.swap i j) j = active π j := by
  have aux (k : V) (hk : k ≤ j) : Equiv.swap i j k ≤ j := by
    by_cases hi : k = i
    · simp [hi]
    by_cases hj : k = j
    · simpa [hj] using h
    simpa [Equiv.swap_apply_of_ne_of_ne hi hj] using hk
  ext a
  simp only [active, mem_image, initial_mem, Equiv.Perm.mul_apply]
  constructor
  · rintro ⟨k, hk, rfl⟩
    exact ⟨_, aux k hk, rfl⟩
  · rintro ⟨k, hk, rfl⟩
    exact ⟨_, aux k hk, by simp⟩

variable (good : Finset V → Prop) (pick : Finset V → V)

def score (π : Order V) (j : V) : ℝ := if good (active π j) then 1 else 0

def hit (π : Order V) (j i : V) : ℝ :=
  if good (active π j) ∧ π i = pick (active π j) then 1 else 0

theorem swap_sum {j i : V} (hi : i ∈ initial j) :
    ∑ π : Order V, hit good pick π j j = ∑ π : Order V, hit good pick π j i := by
  rw [← Equiv.sum_comp (Equiv.mulRight (Equiv.swap i j))
        (fun π => hit good pick π j j)]
  refine sum_congr rfl fun π _ => ?_
  change hit good pick (π * Equiv.swap i j) j j = _
  simp only [hit, swap_initial π (initial_mem.mp hi), Equiv.Perm.mul_apply, Equiv.swap_apply_right]

variable (valid : ∀ S, good S → pick S ∈ S)
include valid in
theorem weighted_step (j : V) :
    (∑ π : Order V, score good π j) / (initial j).card =
      ∑ π : Order V, hit good pick π j j := by
  have nj : 0 < (initial j).card := card_pos.mpr ⟨j, initial_mem.mpr le_rfl⟩
  rw [div_eq_iff (by positivity : ((initial j).card : ℝ) ≠ 0), mul_comm]
  calc
    _ = ∑ π : Order V, ∑ i ∈ initial j, hit good pick π j i := by
      refine sum_congr rfl fun π _ => ?_
      by_cases h : good (active π j)
      · obtain ⟨i, hi, hp⟩ := mem_image.mp (valid _ h)
        change π i = pick (active π j) at hp
        simp [hit, score, h, ← hp, hi]
      · simp [hit, score, h]
    _ = ∑ _i ∈ initial j, ∑ π : Order V, hit good pick π j j := by
      rw [sum_comm]
      exact sum_congr rfl fun i hi => (swap_sum good pick hi).symm
    _ = _ := by simp

variable (consistent : ∀ S T, S ⊆ T → good S → good T → pick S = pick T)
include consistent in
theorem one_arrival (π : Order V) : (∑ j, hit good pick π j j) ≤ 1 := by
  let chosen (j : V) := good (active π j) ∧ π j = pick (active π j)
  have agree (i j : V) (le : i ≤ j) (a : chosen i) (b : chosen j) : i = j := by
    apply π.injective
    exact a.2.trans ((consistent _ _ (nested π le) a.1 b.1).trans b.2.symm)
  by_cases hx : ∃ i, chosen i
  · obtain ⟨i, hi⟩ := hx
    rw [sum_eq_single_of_mem i (mem_univ i)]
    · simp [hit, hi.1, hi.2]
    · intro j _ hji
      apply if_neg
      intro hj
      exact hji ((le_total j i).elim (fun h => agree j i h hj hi)
                                      (fun h => (agree i j h hi hj).symm))
  · have none : ∀ i, ¬chosen i := not_exists.mp hx
    simp only [chosen] at none
    simp [hit, none]

include valid consistent in
theorem harmonic :
    (∑ j, (∑ π : Order V, score good π j) / (initial j).card) ≤
      Fintype.card (Order V) := by
  simp_rw [weighted_step good pick valid]
  rw [sum_comm]
  exact (sum_le_sum (fun π _ => one_arrival good pick consistent π)).trans
    (by simp)

#print axioms harmonic

end Arrival

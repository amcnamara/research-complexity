import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! One observer input at a terminal node. Include a dummy question
accepted by every label in any otherwise empty block. -/

namespace WeightLeaf

open Finset
open scoped Classical

variable {J Z A : Type} [Fintype J] [Fintype A]

/-- ok is the set of labels giving the required bit. -/
noncomputable def touched (ask : J → Z → Prop) (ok : Z → Finset A)
    (S : Finset A) : Finset J :=
  univ.filter fun j => ∃ z, ask j z ∧ ∀ l ∈ S, l ∉ ok z

theorem mean (ask : J → Z → Prop) (ok : Z → Finset A)
    (p : A → ℝ) (hp : ∀ l, 0 ≤ p l) (one : ∑ l, p l = 1)
    (pick : J → Z) (valid : ∀ j, ask j (pick j)) :
    ∑ j, (1 - ∑ l ∈ ok (pick j), p l) ≤
      ∑ l, p l * (#(touched ask ok {l}) : ℝ) := by
  have point (j : J) : 1 - ∑ l ∈ ok (pick j), p l ≤
      ∑ l, if j ∈ touched ask ok {l} then p l else 0 := by
    have eq := sum_add_sum_compl (ok (pick j)) p
    rw [one] at eq
    rw [show 1 - ∑ l ∈ ok (pick j), p l = ∑ l ∈ (ok (pick j))ᶜ, p l by linarith,
        ← sum_filter]
    refine sum_le_sum_of_subset_of_nonneg ?_ (fun l _ _ => hp l)
    intro l h
    refine mem_filter.mpr ⟨mem_univ l, mem_filter.mpr
      ⟨mem_univ j, pick j, valid j, ?_⟩⟩
    intro a ha
    rw [mem_singleton.mp ha]
    exact mem_compl.mp h
  refine (sum_le_sum (fun j _ => point j)).trans_eq ?_
  rw [sum_comm]
  apply sum_congr rfl
  intro l _
  rw [← sum_filter]
  simp [mul_comm]

/-- The step giving (4), before the scalar logarithm estimate.
v n is the relative cost of a branch touching n blocks, u l its
specialization to a singleton and p l the normalized singleton weight. -/
theorem tail (ask : J → Z → Prop) (ok : Z → Finset A)
    (work : ∀ j, ∃ a, ∀ z, ask j z → a ∈ ok z)
    (p u : A → ℝ) (v : ℕ → ℝ) (hp : ∀ l, 0 ≤ p l) (one : ∑ l, p l = 1)
    (scale : ∀ l, u l ≤ (Fintype.card A : ℝ) * p l)
    (v0 : v 0 = 1) (dec : Antitone v)
    (terminal : ∀ H : Finset A, H.Nonempty → H ≠ univ →
       1 < v #(touched ask ok H) + ∑ a ∈ Hᶜ, u a)
    (s : ℝ) (pos : 0 < s) (small : (Fintype.card A : ℝ) * s < 1) :
    1 - (Fintype.card A : ℝ)^2 * s <
      v #(univ.filter fun j => ∃ z, ask j z ∧ ∑ a ∈ ok z, p a ≤ s) := by
  let H := univ.filter fun a => s < p a
  have nonempty : H.Nonempty := by
    by_contra no
    have all : ∀ a, p a ≤ s := by
      intro a
      exact le_of_not_gt (fun h => no ⟨a, mem_filter.mpr ⟨mem_univ _, h⟩⟩)
    have h := sum_le_sum (s := univ) (fun a _ => all a)
    rw [one] at h
    simp only [sum_const, card_univ, nsmul_eq_mul] at h
    exact (not_lt_of_ge h) small
  have sub : (univ.filter fun j => ∃ z, ask j z ∧ ∑ a ∈ ok z, p a ≤ s)
      ⊆ touched ask ok H := by
    intro j hj
    obtain ⟨z, hz, few⟩ := (mem_filter.mp hj).2
    refine mem_filter.mpr ⟨mem_univ j, z, hz, ?_⟩
    intro a ha haok
    exact (not_le_of_gt (mem_filter.mp ha).2)
      ((single_le_sum (fun l _ => hp l) haok).trans few)
  refine lt_of_lt_of_le ?_ (dec (card_le_card sub))
  by_cases full : H = univ
  · have none : touched ask ok H = ∅ := by
      ext j
      simp
      intro hj
      obtain ⟨a, ha⟩ := work j
      obtain ⟨z, hz, misses⟩ := (mem_filter.mp hj).2
      exact misses a (full ▸ mem_univ a) (ha z hz)
    have cardpos : (0 : ℝ) < Fintype.card A := by
      obtain ⟨a, _⟩ := nonempty
      exact Nat.cast_pos.mpr (Fintype.card_pos_iff.mpr ⟨a⟩)
    rw [none, card_empty, v0]
    exact sub_lt_self _ (mul_pos (pow_pos cardpos _) pos)
  have nn := Nat.cast_nonneg (α := ℝ) (Fintype.card A)
  have few : ∑ a ∈ Hᶜ, u a ≤ (Fintype.card A : ℝ)^2 * s := by
    calc
      _ ≤ ∑ _a ∈ Hᶜ, (Fintype.card A : ℝ) * s := by
        apply sum_le_sum
        intro a ha
        have h : p a ≤ s := le_of_not_gt (fun e =>
          mem_compl.mp ha (mem_filter.mpr ⟨mem_univ a, e⟩))
        exact (scale a).trans (mul_le_mul_of_nonneg_left h nn)
      _ ≤ ∑ _a : A, (Fintype.card A : ℝ) * s :=
        sum_le_univ_sum_of_nonneg (fun _ => mul_nonneg nn pos.le)
      _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul, sq, mul_assoc]
  linarith [terminal H nonempty full]

#print axioms mean
#print axioms tail

end WeightLeaf

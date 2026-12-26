import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card

/-! Reallocate the edges on the old active common labels. -/
namespace Induced

open Finset

variable {V : Type} [DecidableEq V]

def Simple (G : V → Finset V) : Prop :=
  (∀ i, i ∉ G i) ∧ (∀ i j, j ∈ G i ↔ i ∈ G j)

def move (G : V → Finset V) (u v w i : V) : Finset V :=
  if i = u then (G u).erase w else
  if i = v then insert w (G v) else
  if i = w then insert v ((G w).erase u) else G i

theorem donor {G : V → Finset V} (g : Simple G) {u v : V}
    (gap : (G v).card + 1 < (G u).card) :
    ∃ w, w ≠ u ∧ w ≠ v ∧ w ∈ G u ∧ w ∉ G v := by
  have bigger : ¬ G u ⊆ insert v (G v) := by
    intro sub
    have bound := card_le_card sub
    rw [card_insert_of_not_mem (g.1 v)] at bound
    omega
  obtain ⟨w, hw, ne⟩ := not_subset.mp bigger
  exact ⟨w, fun eq => g.1 u (eq ▸ hw), fun eq => ne (eq.symm ▸ mem_insert_self _ _),
    hw, fun h => ne (mem_insert_of_mem h)⟩

theorem move_simple {G : V → Finset V} (g : Simple G) {u v w : V}
    (uv : u ≠ v) (wu : w ≠ u) (wv : w ≠ v) : Simple (move G u v w) := by
  constructor
  · intro i
    by_cases a : i = u
    · subst i; simp [move, g.1]
    by_cases b : i = v
    · subst i; simp [move, uv.symm, wv.symm, g.1]
    by_cases c : i = w
    · subst i; simp [move, wu, wv, g.1]
    simp [move, a, b, c, g.1]
  · intro i j
    have uw := wu.symm
    have vw := wv.symm
    simp only [move]
    split_ifs <;> subst_vars <;>
      simp_all only [mem_insert, mem_erase, ne_eq, not_false_eq_true, not_true_eq_false,
        true_or, false_or, false_and, true_and, and_true, and_false, or_true, or_false,
        iff_self, or_self, and_self] <;>
      try exact g.2 _ _

variable [Fintype V]

theorem sums {G : V → Finset V} (g : Simple G) {u v w : V}
    (uv : u ≠ v) (wu : w ≠ u) (wv : w ≠ v) (yes : w ∈ G u) (no : w ∉ G v)
    (f : ℕ → ℕ) :
    (∑ i, f ((move G u v w i).card)) + f (G u).card + f (G v).card =
    (∑ i, f (G i).card) + f ((G u).card - 1) + f ((G v).card + 1) := by
  have out : ∀ i ∈ (univ.erase u).erase v, (move G u v w i).card = (G i).card := by
    intro i hi
    simp only [mem_erase, mem_univ, and_true] at hi
    by_cases a : i = w
    · subst i
      have avoid : v ∉ (G w).erase u := fun h => no ((g.2 w v).mp (mem_of_mem_erase h))
      simp only [move, if_neg wu, if_neg wv, if_true, card_insert_of_not_mem avoid]
      exact card_erase_add_one ((g.2 u w).mp yes)
    simp [move, hi.2, hi.1, a]
  have hu : u ∈ (univ : Finset V) := mem_univ _
  have hv : v ∈ univ.erase u := mem_erase.mpr ⟨uv.symm, mem_univ _⟩
  have same : (∑ i ∈ (univ.erase u).erase v, f ((move G u v w i).card)) =
      ∑ i ∈ (univ.erase u).erase v, f (G i).card :=
    sum_congr rfl (fun i hi => congrArg f (out i hi))
  rw [← sum_erase_add _ _ hu, ← sum_erase_add _ _ hv, same,
      ← sum_erase_add _ (fun i => f (G i).card) hu,
      ← sum_erase_add _ (fun i => f (G i).card) hv]
  have left : (move G u v w u).card = (G u).card - 1 := by
    simp [move, card_erase_of_mem yes]
  have right : (move G u v w v).card = (G v).card + 1 := by
    simp [move, uv.symm, card_insert_of_not_mem no]
  rw [left, right]
  omega

/-- The input is any simple realization satisfying the aggregate budget.
Produce another one of the same size with the pointwise degree bound. -/
theorem cap (G : V → Finset V) (g : Simple G) (B : ℕ)
    (avg : (∑ i, (G i).card) ≤ Fintype.card V * B) :
    ∃ F : V → Finset V, Simple F ∧ (∑ i, (F i).card) = (∑ i, (G i).card) ∧
      ∀ i, (F i).card ≤ B := by
  classical
  let ok (k : ℕ) := ∃ F : V → Finset V, Simple F ∧
    (∑ i, (F i).card) = (∑ i, (G i).card) ∧ (∑ i, ((F i).card - B)) = k
  have existsOk : ∃ k, ok k := ⟨_, G, g, rfl, rfl⟩
  obtain ⟨F, h, size, best⟩ := Nat.find_spec existsOk
  refine ⟨F, h, size, ?_⟩
  intro u
  by_contra! high
  have low : ∃ v, (F v).card < B := by
    by_contra! allHigh
    have bad : (∑ _i : V, B) < ∑ i, (F i).card :=
      sum_lt_sum (fun i _ => allHigh i) ⟨u, mem_univ _, high⟩
    rw [sum_const_nat (fun _ _ => rfl), card_univ, size] at bad
    exact (not_lt_of_ge avg) bad
  obtain ⟨v, lt⟩ := low
  have uv : u ≠ v := by rintro rfl; omega
  obtain ⟨w, wu, wv, yes, no⟩ := donor h (u := u) (v := v) (by omega)
  have eq := sums h uv wu wv yes no (fun n => n)
  have dec := sums h uv wu wv yes no (fun n => n-B)
  have le : Nat.find existsOk ≤ ∑ i, ((move F u v w i).card - B) :=
    Nat.find_min' existsOk ⟨move F u v w, move_simple h uv wu wv, by omega, rfl⟩
  omega

#print axioms donor
#print axioms move_simple
#print axioms sums
#print axioms cap

end Induced

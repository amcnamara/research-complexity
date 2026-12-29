import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Interval
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OmittedArcs
open Finset

/-- Distinct integral drops at one vertex pay at least the triangular number. -/
theorem distinctDrops (s : Finset ℕ) :
    s.card * s.card ≤ 2 * (∑ a ∈ s, a) + s.card := by
  induction s using Finset.strongInductionOn
  · rename_i s ih
    by_cases live : s.Nonempty
    · let m := s.max' live
      have hm : m ∈ s := s.max'_mem live
      have step := ih (s.erase m) (erase_ssubset hm)
      have capacity : (s.erase m).card ≤ m := by
        have hs : s.erase m ⊆ range m := by
          intro x hx
          obtain ⟨hne,mem⟩ := mem_erase.mp hx
          have hle : x ≤ m := le_max' s x mem
          exact mem_range.mpr (by omega)
        simpa only [card_range] using card_le_card hs
      have hs : (∑ a ∈ s.erase m, a) + m = ∑ a ∈ s, a :=
        sum_erase_add _ _ hm
      have sz := card_erase_add_one hm
      nlinarith
    · rw [not_nonempty_iff_eq_empty.mp live]
      simp

/-- Bound the count by all available upward differences at this base. -/
theorem star {I : Type} (s t : Finset I) (sub : t ⊆ s)
    (F : ℕ) (g : I → ℕ) (down : ∀ i ∈ s, g i ≤ F)
    (distinct : (t : Set I).InjOn g) :
    t.card * t.card ≤ 2 * (∑ i ∈ s, (F - g i)) + t.card := by
  have inj : (t : Set I).InjOn (fun i => F - g i) := by
    intro i hi j hj eq
    have h1 := down i (sub hi)
    have h2 := down j (sub hj)
    apply distinct hi hj
    dsimp at eq
    omega
  have h := distinctDrops (t.image (fun i => F - g i))
  rw [card_image_of_injOn inj, sum_image inj] at h
  have more : (∑ i ∈ t, (F - g i)) ≤ ∑ i ∈ s, (F - g i) :=
    sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Nat.zero_le _)
  exact h.trans (by omega)

/-- Pair the two ends of each upward edge to compute its mean variation. -/
theorem signedSum {I V : Type} [Fintype V] [Fintype I]
    (F : V → ℤ) (move : I → V ≃ V)
    (sign diff : I → V → ℤ)
    (identity : ∀ i x, diff i x + diff i (move i x) =
        F x * sign i x + F (move i x) * sign i (move i x)) :
    (∑ x, ∑ i, diff i x) = ∑ x, F x * ∑ i, sign i x := by
  simp_rw [Finset.mul_sum]
  rw [sum_comm, sum_comm (s := (univ : Finset V))]
  apply sum_congr rfl
  intro i _
  have h := sum_congr (s₁ := (univ : Finset V)) rfl (fun x _ => identity i x)
  rw [sum_add_distrib, sum_add_distrib] at h
  have d := Equiv.sum_comp (move i) (diff i)
  have g : ∑ x, F (move i x) * sign i (move i x) = ∑ x, F x * sign i x :=
    Equiv.sum_comp (move i) (fun x => F x * sign i x)
  omega

#print axioms distinctDrops
#print axioms star
#print axioms signedSum
end OmittedArcs

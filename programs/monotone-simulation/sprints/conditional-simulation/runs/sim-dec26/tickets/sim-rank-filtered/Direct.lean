import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

namespace Filtered

/-- In a central slot neither endpoint of its length r window
can be reached by wrapping from another slot. -/
theorem nowrap {d r q j t : ℕ} (hq : q < d) (hj : j < r)
    (ht : r ≤ t) (hit : (q+j) % d = t) : q+j = t := by
  by_cases h : q+j < d
  · rwa [Nat.mod_eq_of_lt h] at hit
  rw [Nat.mod_eq_sub_mod (by omega)] at hit
  have le := Nat.mod_le (q+j-d) d
  omega

/-- For two fresh mains from one side, a cyclic helper at a common
index of all nine lists is seen by the central one alone. -/
theorem window {d r p q : ℕ} (hr : 0 < r) (fit : p+r ≤ d)
    (hp : r ≤ p) (hq : q < d) (ne : q ≠ p) :
    ∃ t : ℕ, (∃ i < r, (p+i) % d = t) ∧ ¬∃ j < r, (q+j) % d = t := by
  by_cases h : ∃ j < r, (q+j) % d = p
  · obtain ⟨j, hj, hit⟩ := h
    have a := nowrap hq hj hp hit
    refine ⟨p+(r-1), ⟨r-1, by omega, Nat.mod_eq_of_lt (by omega)⟩, ?_⟩
    rintro ⟨i, hi, he⟩
    have b := nowrap hq hi (by omega) he
    omega
  exact ⟨p, ⟨0, hr, Nat.mod_eq_of_lt (by omega)⟩, h⟩

open Finset

/-- Inside the D labels seen by the main, nine distinct unused helper
positions plus the two excluded core positions give enough capacity. -/
theorem direct {V : Type} [DecidableEq V] {row inside : Finset V}
    (sub : inside ⊆ row) (u b : V) (ne : u ≠ b)
    (hu : u ∈ row \ inside) (hb : b ∈ row \ inside)
    (f : Fin 9 → V) (inj : Function.Injective f)
    (hide : ∀ i, f i ∈ row \ inside ∧ f i ≠ u ∧ f i ≠ b) :
    inside.card + 11 ≤ row.card := by
  let W := univ.image f
  have size : W.card = 9 := by
    simp [W, card_image_of_injective _ inj]
  have avoid (i : V) (hi : i ∈ W) : i ∈ row \ inside ∧ i ≠ u ∧ i ≠ b := by
    obtain ⟨j, _, rfl⟩ := mem_image.mp hi
    exact hide j
  have miss : b ∉ W := fun h => (avoid b h).2.2 rfl
  have more : u ∉ insert b W := by
    simp [ne, show u ∉ W from fun h => (avoid u h).2.1 rfl]
  have incl : insert u (insert b W) ⊆ row \ inside := by
    intro i hi
    rcases mem_insert.mp hi with rfl | h
    · exact hu
    rcases mem_insert.mp h with rfl | h
    · exact hb
    exact (avoid i h).1
  have bound := card_le_card incl
  rw [card_insert_of_not_mem more, card_insert_of_not_mem miss,
    size, card_sdiff sub] at bound
  omega

#print axioms nowrap
#print axioms window
#print axioms direct

end Filtered

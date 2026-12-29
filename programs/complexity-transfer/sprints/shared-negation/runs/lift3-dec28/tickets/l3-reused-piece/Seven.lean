import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

namespace CrossingChoices

/-- Applied to the code of varying crossing bits. A fiber of this code
    fixes all crossing coordinates on the survivors. -/
theorem fibers {α β : Type} [Fintype β] [DecidableEq β] (S : Finset α)
    (g : α → β) (h : ℕ) (small : ∀ j, (S.filter (fun x => g x = j)).card ≤ h) :
    S.card ≤ Fintype.card β * h := by
  calc
    _ = ∑ _x ∈ S, 1 := by simp
    _ = ∑ j : β, ∑ _x ∈ S.filter (fun x => g x = j), 1 := by
      rw [Finset.sum_fiberwise_of_maps_to (g := g) (fun _ _ => Finset.mem_univ _)]
    _ ≤ ∑ _j : β, h := by
      apply Finset.sum_le_sum
      intro j _
      simpa using small j
    _ = Fintype.card β * h := by simp

/-- A surviving fraction beating the individual fiber bound by 2^b
    cannot be encoded by fewer than b bits. -/
theorem vary {α : Type} (S : Finset α) (q b h : ℕ) (pos : 0 < h)
    (g : α → Fin q → Bool)
    (small : ∀ j, (S.filter (fun x => g x = j)).card ≤ h)
    (big : 2^b * h ≤ S.card) : b ≤ q := by
  have cap := fibers S g h small
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at cap
  by_contra! lt
  exact Nat.not_le.mpr (Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_right (by decide : 1 < 2) lt)
    pos) (big.trans cap)

/-- One choice before conditioning, first on 16 tuples and then on 2 bits. -/
theorem majority {α β : Type} [Fintype β] [Nonempty β] [DecidableEq β]
    (S : Finset α) (g : α → β) :
    ∃ j, S.card ≤ Fintype.card β * (S.filter (fun x => g x = j)).card := by
  obtain ⟨j, _, hj⟩ := Finset.exists_max_image Finset.univ
    (fun j => (S.filter (fun x => g x = j)).card) Finset.univ_nonempty
  exact ⟨j, fibers S g _ (fun i => hj i (Finset.mem_univ _))⟩

theorem fresh {α : Type} (free blocked : Finset α) {a m ρ : ℕ}
    (ha : 4 ≤ a) (many : a / 2 ≤ free.card) (cap : blocked.card ≤ 14*m*ρ)
    (rounds : m * (112*ρ) ≤ a) : ∃ e ∈ free, e ∉ blocked := by
  have h : 8 * (14*m*ρ) ≤ a := by
    convert rounds using 1
    ring
  apply Finset.exists_mem_not_mem_of_card_lt_card
  omega

/-- One new conflict, one added repair, and the six other pins.
    Old conflicts at a later top are just one dimension down. -/
theorem phase {r : ℕ} (residue : r % 7 = 2) (room : 7 ≤ r) :
    (r-2)/7 = r/7 ∧ (r-1)/7 = r/7 ∧
    (r-7)/7 + 1 = r/7 ∧ (r-7)%7 = 2 := by omega

theorem price {n a b c d e f g : ℕ}
    (f0 : n ≤ 16*a) (f1 : a ≤ 2*b) (f2 : b ≤ 2*c)
    (f3 : c ≤ 2*d) (f4 : d ≤ 2*e) (f5 : e ≤ 2*f) (f6 : f ≤ 2*g) :
    n ≤ 2^10 * g := by omega

#print axioms fibers
#print axioms vary
#print axioms majority
#print axioms fresh
#print axioms phase
#print axioms price

end CrossingChoices

import Mathlib.Data.Finset.Sort

/- Address-level certificate checks only. An address is a natural number in
the canonical encoding. The verifier uses membership, not a list of full faces. -/
namespace SignedInventory

def accepts (full : Finset Nat) (k : Nat) (xs : List Nat) : Prop :=
  xs.length = k ∧ xs.Sorted (· < ·) ∧ ∀ i ∈ xs, i ∈ full

/-- An advertised upper bound supplies at most one list of that length.
Acceptance requires the bound to be attained. -/
theorem list_check (full : Finset Nat) (k : Nat) (xs : List Nat)
    (bound : full.card ≤ k) :
    accepts full k xs ↔ full.card = k ∧ xs = full.sort (· ≤ ·) := by
  constructor
  · rintro ⟨len, sorted, covered⟩
    have card : xs.toFinset.card = k :=
      (List.toFinset_card_of_nodup sorted.nodup).trans len
    have incl : xs.toFinset ⊆ full := by
      intro i hi
      exact covered i (List.mem_toFinset.mp hi)
    have eq := Finset.eq_of_subset_of_card_le incl (card.symm ▸ bound : full.card ≤ xs.toFinset.card)
    have canon := (List.toFinset_sort (· ≤ ·) sorted.nodup).mpr sorted.le_of_lt
    rw [eq] at canon card
    exact ⟨card, canon.symm⟩
  · rintro ⟨hk, rfl⟩
    exact ⟨(Finset.length_sort _).trans hk, Finset.sort_sorted_lt _,
      fun _ h => (Finset.mem_sort _).mp h⟩

/-- Model the half containing the supplied positive face by counts p,m.
The opposite half has counts q,n. On an error of the side vote the first
half has strictly negative net charge (agreement and coverage). -/
theorem reversed_vote (p m q n : Nat) (pos : 1 ≤ p) (net : p + q = m + n + 1)
    (wrong : p < m) (cap : p + m + q + n ≤ 5) :
    p = 1 ∧ m = 2 ∧ q = 2 ∧ n = 0 ∧ p + m + q + n = 5 := by
  omega

theorem bottom_pair (p m : Nat) (net : p = m + 1) :
    p + m = 1 + 2 * m ∧ ((p + m) - 1) / 2 = m := by
  omega

/-- The blank value is fixed. Some whole half of the singleton inputs
disagrees with it, regardless of which convention the extension picked. -/
theorem disagreeing_half {α : Type} (f : Option (Bool × α) → Bool)
    (singleton : ∀ b i, f (some (b, i)) = b) :
    ∃ b, ∀ i, f (some (b, i)) ≠ f none := by
  refine ⟨!(f none), fun i => ?_⟩
  rw [singleton]
  cases f none <;> decide

#print axioms list_check
#print axioms reversed_vote
#print axioms bottom_pair
#print axioms disagreeing_half

end SignedInventory

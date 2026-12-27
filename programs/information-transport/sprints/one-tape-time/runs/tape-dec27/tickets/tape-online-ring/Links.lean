import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Count links between successive visits to each slot. A visit can touch
    a slot many times. Only the set touched within it enters the count. -/
namespace TapeRing
open Finset

variable {V : Type} [Fintype V]

def visits (S : V → Finset ℕ) (i : ℕ) : ℕ :=
  (univ.filter (fun v ↦ i ∈ S v)).card

def links (B : ℕ) (S : V → Finset ℕ) : ℕ :=
  ∑ i ∈ range B, (visits S i - 1)

theorem all_slots (B : ℕ) (S : V → Finset ℕ) :
    links B S ≤ B * (Fintype.card V - 1) := by
  calc
    links B S ≤ ∑ _i ∈ range B, (Fintype.card V - 1) := by
      refine sum_le_sum fun i _ ↦ Nat.sub_le_sub_right ?_ 1
      exact card_le_univ _
    _ = _ := by simp

/-- Each visit with r turns sees at most r+1 slots. Starting at zero,
    slots i < B with i ≤ the total turns all occur. -/
theorem returning (B : ℕ) (S : V → Finset ℕ) (turns : V → ℕ)
    (nonempty : 0 < Fintype.card V)
    (legal : ∀ v, S v ⊆ range B)
    (step : ∀ v, (S v).card ≤ turns v + 1)
    (first : ∀ i, i < B → i ≤ ∑ v, turns v → ∃ v, i ∈ S v) :
    links B S ≤ min (B * (Fintype.card V - 1))
      ((Fintype.card V - 1) + ((∑ v, turns v) + 1 - B)) := by
  refine le_min (all_slots B S) ?_
  let R := ∑ v, turns v
  have total : ∑ i ∈ range B, visits S i ≤ R + Fintype.card V := by
    calc
      _ = ∑ i ∈ range B, ∑ v, if i ∈ S v then 1 else (0 : ℕ) := by
        simp [visits]
      _ = ∑ v, ∑ i ∈ range B, if i ∈ S v then 1 else (0 : ℕ) := sum_comm
      _ = ∑ v, (S v).card := by
        refine sum_congr rfl fun v _ ↦ ?_
        have eq : (range B).filter (fun i ↦ i ∈ S v) = S v := by
          ext i
          simp only [mem_filter]
          exact and_iff_right_of_imp (fun hi ↦ legal v hi)
        rw [sum_boole, eq]
        simp
      _ ≤ ∑ v, (turns v + 1) := sum_le_sum (fun v _ ↦ step v)
      _ = _ := by simp [sum_add_distrib, R]
  have gain : links B S + min B (R+1) ≤ ∑ i ∈ range B, visits S i := by
    have count : (∑ i ∈ range B, if i < R+1 then 1 else (0 : ℕ)) = min B (R+1) := by
      have eq : (range B).filter (fun i ↦ i < R+1) = range (min B (R+1)) := by
        ext i
        simp [lt_min_iff]
      simp [eq]
    unfold links
    rw [← count, ← sum_add_distrib]
    refine sum_le_sum fun i hi ↦ ?_
    split
    · have seen : 0 < visits S i := by
        obtain ⟨v, hv⟩ := first i (mem_range.mp hi) (by change i ≤ R; omega)
        exact card_pos.mpr ⟨v, mem_filter.mpr ⟨mem_univ v, hv⟩⟩
      omega
    · omega
  change links B S ≤ (Fintype.card V - 1) + (R + 1 - B)
  omega

/-- k full batches followed by one nonempty batch of size a.
    Omit the final return after its last submission. -/
theorem two_pass (B k a : ℕ) (ha : 1 ≤ a) (hb : a ≤ B) :
    let q := k * B + a
    let R := 2 * (k * B) + B + (a - 1)
    q ≤ R + 1 - B ∧ R + 1 - B < 2 * q ∧ R ≤ 2 * q + B - 1 := by
  dsimp
  omega

#print axioms all_slots
#print axioms returning
#print axioms two_pass
end TapeRing

import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Finset.SDiff
import Mathlib.Tactic.Linarith

/-! A shared list of conflicting pairs of large sets permits a single
bit per deletion. The list can be arbitrarily long. -/
namespace Side
variable {I : Type*} [DecidableEq I]
abbrev Test (I : Type*) := Finset I × Finset I

def step (e : Test I) (b : Bool) := if b then e.2 else e.1

def chooseBit (S : Finset I) (e : Test I) : Bool :=
  decide (¬ Disjoint S e.1)

def encode (S : Finset I) : List (Test I) → Finset I → List Bool
  | [], _ => []
  | e :: rest, U =>
    if e.1 ∪ e.2 ⊆ U then
      chooseBit S e :: encode S rest (U \ step e (chooseBit S e))
    else encode S rest U

def replay : List (Test I) → Finset I → List Bool → Finset I
  | [], U, _ => U
  | e :: rest, U, bits =>
    if e.1 ∪ e.2 ⊆ U then
      replay rest (U \ step e (bits.headD false)) bits.tail
    else replay rest U bits

open Finset
/-- With arbitrary trailing padding, all true indices survive, every
listed test loses a site, and each bit pays for at least t deletions. -/
theorem eliminate (S : Finset I) (t : ℕ) (pos : 0 < t) (L : List (Test I))
    (valid : ∀ e ∈ L, t ≤ e.1.card ∧ t ≤ e.2.card ∧
      (Disjoint S e.1 ∨ Disjoint S e.2))
    (U : Finset I) (inside : S ⊆ U) (pad : List Bool) :
    let bits := encode S L U
    let kept := replay L U (bits ++ pad)
    S ⊆ kept ∧ kept ⊆ U ∧
      (∀ e ∈ L, ¬ e.1 ∪ e.2 ⊆ kept) ∧
      bits.length * t + kept.card ≤ U.card := by
  induction L generalizing U with
  | nil => simp [replay, encode, inside]
  | cons e rest ih =>
    have tail : ∀ a ∈ rest, t ≤ a.1.card ∧ t ≤ a.2.card ∧
        (Disjoint S a.1 ∨ Disjoint S a.2) :=
      fun a ha => valid a (List.mem_cons_of_mem _ ha)
    simp only [encode, replay]
    by_cases hit : e.1 ∪ e.2 ⊆ U
    · simp only [if_pos hit, List.cons_append, List.headD_cons, List.tail_cons, List.length_cons]
      let A := step e (chooseBit S e)
      have data : t ≤ A.card ∧ Disjoint S A ∧ A ⊆ e.1 ∪ e.2 := by
        obtain ⟨l,r,d⟩ := valid e List.mem_cons_self
        by_cases hl : Disjoint S e.1
        · have a : A = e.1 := by simp [A, step, chooseBit, hl]
          rw [a]
          exact ⟨l, hl, subset_union_left⟩
        · have a : A = e.2 := by simp [A, step, chooseBit, hl]
          rw [a]
          exact ⟨r, d.resolve_left hl, subset_union_right⟩
      obtain ⟨lo, sep, sub⟩ := data
      have keep : S ⊆ U \ A := subset_sdiff.mpr ⟨inside, sep⟩
      obtain ⟨yes,small,no,cost⟩ := ih tail (U \ A) keep
      refine ⟨yes, small.trans sdiff_subset, ?_, ?_⟩
      · intro b hb
        rcases List.mem_cons.mp hb with rfl|hb
        · intro both
          obtain ⟨v,hv⟩ := card_pos.mp (pos.trans_le lo)
          exact (mem_sdiff.mp (small (both (sub hv)))).2 hv
        · exact no _ hb
      · have paid := card_sdiff_add_card_eq_card (sub.trans hit)
        rw [Nat.add_mul, Nat.one_mul]
        change (encode S rest (U \ A)).length * t + t +
          (replay rest (U \ A) (encode S rest (U \ A) ++ pad)).card ≤ U.card
        omega
    · simp only [if_neg hit]
      obtain ⟨yes,small,no,cost⟩ := ih tail U inside
      refine ⟨yes, small, ?_, cost⟩
      intro b hb
      rcases List.mem_cons.mp hb with rfl|hb
      · exact fun both => hit (both.trans small)
      · exact no _ hb

#print axioms eliminate
end Side

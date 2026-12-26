import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TournamentLists
open Finset

variable {V Ω : Type*} [DecidableEq V]

/-- Each protected success after the earliest one must contain
    an asserted block from the immediately preceding prefix. -/
theorem charge (good : Finset ℕ) (prev said : ℕ → Finset V) (pick : ℕ → V)
    (inPrev : ∀ i ∈ good, ∀ j ∈ good, i < j → pick i ∈ prev j)
    (kept : ∀ i ∈ good, ∀ j ∈ good, i < j → pick i ∈ said j) :
    good.card ≤ 1 + ∑ j ∈ good, (prev j ∩ said j).card := by
  by_cases h : good.Nonempty
  · let a := good.min' h
    have ha : a ∈ good := min'_mem good h
    have one : ∀ j ∈ good.erase a, 1 ≤ (prev j ∩ said j).card := by
      intro j hj
      obtain ⟨hne, hm⟩ := mem_erase.mp hj
      have lt : a < j := lt_of_le_of_ne (min'_le good j hm) (Ne.symm hne)
      exact card_pos.mpr ⟨pick a, mem_inter.mpr ⟨inPrev a ha j hm lt, kept a ha j hm lt⟩⟩
    have est := sum_le_sum one
    simp at est
    have e := add_sum_erase good (fun j => (prev j ∩ said j).card) ha
    dsimp only at e
    have eq := card_erase_add_one ha
    omega
  · simp [not_nonempty_iff_eq_empty.mp h]

/-- For a fixed later list and uniform earlier prefix, double count
    the hits. No independence of the elements of a prefix is needed. -/
theorem hits (space : Finset Ω) (prev : Ω → Finset V) (said : Finset V)
    (d : ℕ) (freq : ∀ v ∈ said, d * (space.filter (fun x => v ∈ prev x)).card ≤ space.card) :
    d * ∑ x ∈ space, (prev x ∩ said).card ≤ said.card * space.card := by
  have h (x : Ω) : (prev x ∩ said).card =
      ∑ v ∈ said, if v ∈ prev x then 1 else 0 := by
    rw [← sum_filter]
    have e : said.filter (fun v => v ∈ prev x) = prev x ∩ said := by
      ext v
      simp [and_comm]
    simp [e]
  simp_rw [h]
  rw [sum_comm, mul_sum]
  calc
    _ ≤ ∑ _v ∈ said, space.card := by
      apply sum_le_sum
      intro v hv
      rw [← sum_filter]
      simpa using freq v hv
    _ = _ := by simp

#print axioms charge
#print axioms hits
end TournamentLists

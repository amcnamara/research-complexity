import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic

/- A deterministic transcript is a rectangle. The reader can still
   use all its own input at a leaf. We need equality only in one column. -/
namespace Reread

variable {I : Type*} {M : Type*}

theorem mustDiffer
    (msg : Finset I → Finset I → M)
    (answer : Finset I → Finset I → Bool)
    (rect : ∀ a b, msg a a = msg b b → msg b a = msg a a)
    (readout : ∀ a b c, msg a c = msg b c → answer a c = answer b c)
    (off : ∀ a, answer a a = false)
    (on : ∀ a b : Finset I, a.card ≤ b.card → ¬ b ⊆ a → answer b a = true) :
    Function.Injective (fun s => msg s s) := by
  have leCase : ∀ a b : Finset I, msg a a = msg b b → a.card ≤ b.card → a = b := by
    intro a b h hsize
    by_contra ne
    have hns : ¬ b ⊆ a := fun hsub =>
      ne (Finset.eq_of_subset_of_card_le hsub hsize).symm
    have hval := readout b a a (rect a b h)
    rw [off, on a b hsize hns] at hval
    contradiction
  intro a b h
  rcases le_total a.card b.card with size | size
  · exact leCase a b h size
  · exact (leCase b a (Eq.symm h) size).symm

theorem bits (s : Finset I) (r : ℕ) (unused : Finset M)
    (limit : unused.card ≤ 2^r)
    (tag : Finset I → M) (image : ∀ t ∈ s.powerset, tag t ∈ unused)
    (distinct : Set.InjOn tag (↑s.powerset)) :
    s.card ≤ r := by
  have h := Finset.card_le_card_of_injOn tag image distinct
  rw [Finset.card_powerset] at h
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (h.trans limit)

-- The column controls all padding. It uses an arbitrary diagonal
-- subset of size j. At the off input also enable the d changed bits.
theorem fit (a d j z base : ℕ) (pad : base + j = a) (lo : j ≤ z) (hi : z ≤ d) :
    (a ≤ base + z ∧ base + z ≤ a + d) ∧ base + j + d = a + d := by omega

theorem overlap [DecidableEq I] (a b : Finset I) (d r : ℕ)
    (size : b.card = d) (communication : (b \ a).card ≤ r) :
    d - r ≤ (b ∩ a).card := by
  have h := Finset.card_sdiff_add_card_inter b a
  omega

-- In one selected bucket, recover the two reviewed answers and a residual bit.
theorem receiver (v w j : ℕ)
    (low : j*w ≤ v) (high : v < (j+1)*w) (p : Prop) [Decidable p] :
    ((j+1)*w ≤ v + (if p then w else 0)) ↔ p := by
  rw [Nat.add_mul, one_mul] at high ⊢
  by_cases hp : p
  · rw [if_pos hp]
    exact iff_of_true (by omega) hp
  · rw [if_neg hp]
    exact iff_of_false (by omega) hp

#print axioms mustDiffer
#print axioms bits
#print axioms fit
#print axioms overlap
#print axioms receiver
end Reread

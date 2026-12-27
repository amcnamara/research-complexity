import Chain
import Cover
import Tables

/-! One finite instance with the table packing, exact message counts
and a fractional rectangle cover. All counts precede conversion to bits. -/

namespace ExclusionInstance

open ExcludedPositions
open ExclusionCover

abbrev Rows (d : ℕ) := Fin (2*(d+1))
abbrev Labels (n d : ℕ) := Fin (n^(d+1))

/-- Lift each column set unchanged to every comparison label. All weights
have numerator 2 and the same denominator. -/
def coverBound (n d : ℕ) : Prop :=
  (∀ (a : Index (2*(d+1)) n d) (x : Rows d → Fin n) (v : Rows d)
    (S : Finset (Fin n)), left a x → right a v S → x v ∉ S) ∧
  (0 < Fintype.card (Paint n d) ∧
    2 * Fintype.card (Index (2*(d+1)) n d) =
      4 * (2*(d+1)) * d * Fintype.card (Paint n d)) ∧
  (∀ (x : Rows d → Fin n) (v : Rows d) (S : Finset (Fin n)),
    S.card ≤ d → x v ∉ S → Fintype.card (Paint n d) ≤ 2 * (hits d x v S).card)

/-- The second separate code sends a member of Fin n × Fin (n^2).
The observer can send the table label alone. Every chain needs at least
the number of table labels at one boundary. -/
theorem finite_example (n d : ℕ) (hd : 2 ≤ d) (hn : d^2 ≤ n) :
    coverBound n d ∧
    ∃ entry : Labels n d → Fin n → Fin (n^2),
      (∀ (x : Rows d → Fin n) u v r S g, x r ∉ S → legal entry u v r S g →
        (entry v (x u) = entry g (x u) ↔ v = g)) ∧
      correct d entry (fun _ : Rows d → Fin n => ()) (fun _ _ v => v)
        (fun v _ _ g => v = g) ∧
      ∀ (p q : ℕ) (A : (Rows d → Fin n) → Fin (2^p))
        (B : Fin (2^p) → Rows d → Labels n d → Fin (2^q))
        (readBit : Fin (2^q) → Rows d → Finset (Fin n) → Labels n d → Prop),
        correct d entry A B readBit → n^(d+1) ≤ 2^p ∨ n^(d+1) ≤ 2^q := by
  have pos : 0 < d := by omega
  have lt : d < n := by
    have := Nat.mul_le_mul_right d hd
    rw [sq] at hn
    omega
  obtain ⟨entry, agreement⟩ := ExclusionTables.tables n d lt
  refine ⟨⟨complete, total _ _ _ pos, fun x v S => coverage x v S⟩, entry,
    separate entry, ?_, ?_⟩
  · intro x u v r S g _ _ _
    exact Iff.rfl
  intro p q A B readBit ok
  have h := dichotomy pos entry agreement A B readBit ok
  simp only [Rows, Labels, Fintype.card_fin] at h
  rcases h with cost|cost
  · left
    apply le_of_mul_le_mul_right _ (Nat.pow_pos pos : 0 < d^(2*(d+1)))
    refine le_trans ?_ cost
    rw [pow_mul d, pow_mul n, ← mul_pow, sq n]
    exact Nat.pow_le_pow_left (Nat.mul_le_mul_left n hn) _
  · exact Or.inr cost

#print axioms finite_example

end ExclusionInstance

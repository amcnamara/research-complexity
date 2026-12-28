import Mathlib.Data.Nat.Basic

/-! Arithmetic and selection for the two window reductions.
    All intervals are half-open. -/
namespace BinPhases

/-- Simultaneously align all weights of the requested interval in one
valid bin. A possibly incomplete global last bin causes no wraparound. -/
theorem align (B p w r a : ℕ) (hw : 0 < w)
    (capacity : B + p + (w - 1) < r * w) (fits : a + w ≤ p + 1) :
    ∃ d j : ℕ, d < w ∧ j < r ∧
      ∀ x : ℕ, (j * w ≤ B + d + x ∧ B + d + x < j * w + w) ↔
               (a ≤ x ∧ x < a + w) := by
  have modBound := Nat.mod_lt (B + a) hw
  have eqn := Nat.mod_add_div (B + a) w
  rw [Nat.mul_comm w] at eqn
  have existsPad : ∃ d j : ℕ, d < w ∧ B + a + d = j * w := by
    by_cases h : (B + a) % w = 0
    · exact ⟨0, (B+a)/w, by omega, by omega⟩
    · refine ⟨w - (B+a)%w, (B+a)/w + 1, by omega, ?_⟩
      rw [Nat.succ_mul]
      omega
  obtain ⟨d, j, hd, h⟩ := existsPad
  refine ⟨d, j, hd, ?_, ?_⟩
  · by_contra hle
    have z := Nat.mul_le_mul_right w (Nat.le_of_not_gt hle)
    omega
  · intro x
    omega

/-- A natural-number version of moving a possibly negative left endpoint
to zero and capping it at the last admissible full start. -/
theorem cover (P w x u c t : ℕ) (hw : w ≤ P + 1) (bound : x ≤ P)
    (lo : u ≤ x + c * t) (hi : x + c * t < u + w) :
    let a := min (u - c*t) (P + 1 - w)
    a + w ≤ P + 1 ∧ a ≤ x ∧ x < a + w := by
  dsimp
  omega

def live (x u c m t : ℕ) : Prop := t ≤ m ∧ u ≤ x + c*t

/-- The exact guess is present. All live guesses are within their
shifted windows and within q of the exact guess. -/
theorem valid (x u c w q m : ℕ) (lo : u ≤ x + c*m)
    (hi : x + c*m < u + w) (space : w ≤ c*q) :
    live x u c m m ∧ ∀ t, live x u c m t → x + c*t < u + w ∧ m < t + q := by
  refine ⟨⟨le_rfl, lo⟩, ?_⟩
  rintro t ⟨ht, h⟩
  have hmono := Nat.mul_le_mul_left c ht
  refine ⟨by omega, ?_⟩
  by_contra hle
  have z := Nat.mul_le_mul_left c (Nat.le_of_not_gt hle)
  rw [Nat.mul_add] at z
  omega

/-- Distinct numbers at distance strictly less than q have different residues. -/
theorem residue (i j q : ℕ) (h : i < j + q) (g : j < i + q)
    (same : i % q = j % q) : i = j := by
  have a := Nat.mod_add_div i q
  have b := Nat.mod_add_div j q
  rcases lt_trichotomy (i / q) (j / q) with lt | eq | gt
  · have z := Nat.mul_le_mul_left q lt
    rw [Nat.mul_succ] at z
    omega
  · rw [eq] at a
    omega
  · have z := Nat.mul_le_mul_left q gt
    rw [Nat.mul_succ] at z
    omega

/-- Each nonempty selector presented to one programmable copy is one-hot. -/
theorem uniqueGuess (x u c w q m i j : ℕ) (lo : u ≤ x + c*m)
    (hi : x + c*m < u + w) (space : w ≤ c*q)
    (left : live x u c m i) (right : live x u c m j) (same : i % q = j % q) :
    i = j := by
  have limits := (valid x u c w q m lo hi space).2
  have a := (limits i left).2
  have b := (limits j right).2
  exact residue i j q (lt_of_le_of_lt left.1 b) (lt_of_le_of_lt right.1 a) same

#print axioms align
#print axioms cover
#print axioms valid
#print axioms uniqueGuess
end BinPhases

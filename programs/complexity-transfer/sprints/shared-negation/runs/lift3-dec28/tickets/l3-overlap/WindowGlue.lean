import Mathlib.Data.Nat.Log

/-! Root aggregation for a selected, possibly irregular interval.
The window guarantee is a premise on live inputs only. -/
namespace WindowGlue

def readRoot (D c r : ℕ) (root : ℕ → Prop) : Prop :=
  D - 1 ≤ r ∨ ∃ i < 8, c+i < D-1 ∧ c+i ≤ r ∧ root i

/-- Offset i reads its own root at target c+i. Only a true word at
that target must pass. No assumptions on targets larger than r. -/
theorem aggregate (D c r : ℕ) (root : ℕ → Prop) (F : Prop)
    (high : D-1 ≤ r → F)
    (span : r < D-1 → c ≤ r ∧ r ≤ c+7)
    (hit : ∀ i < 8, c+i < D-1 → r = c+i → F → root i)
    (miss : ∀ i < 8, c+i < D-1 → c+i ≤ r → r ≤ c+i+7 → ¬ F → ¬ root i) :
    readRoot D c r root ↔ F := by
  constructor
  · rintro (top | ⟨i, hi, valid, lo, yes⟩)
    · exact high top
    · by_contra no
      have := span (by by_contra h; exact no (high (by omega)))
      exact miss i hi valid lo (by omega) no yes
  · intro yes
    by_cases hi : D-1 ≤ r
    · exact Or.inl hi
    have := span (by omega)
    exact Or.inr ⟨r-c, by omega, by omega, by omega,
      hit (r-c) (by omega) (by omega) (by omega) yes⟩

theorem irregular (D c endRank r : ℕ)
    (lo : c ≤ r) (hi : r < endRank ∨ D-1 ≤ r)
    (width : endRank ≤ c+8) :
    r < D-1 → c ≤ r ∧ r ≤ c+7 := by omega

theorem lastBlock (D m : ℕ) (base : m = (D+2)/8) :
    8*m < D+3 ∧ D-1 ≤ 4*(2*m+1) ∧ D ≤ 8*(m+1) := by omega

/-- The number of adjacent joins that remove exactly one selector level. -/
theorem boundary (m : ℕ) (hm : 1 ≤ m) :
    let k := Nat.clog 2 (m+1)
    let s := 2*m+1 - 2^k
    1 ≤ s ∧ s ≤ m ∧ 2*m+1 - s = 2^k ∧
    ∀ b ≤ m, (2*m+1 - b ≤ 2^k ↔ s ≤ b) := by
  dsimp
  have lo := Nat.le_pow_clog (b := 2) (by decide) (m+1)
  have hi : 2 ^ Nat.clog 2 (m+1) ≤ 2*m := by
    cases e : Nat.clog 2 (m+1) with
    | zero => simp; omega
    | succ j =>
      have h : 2^j < m+1 := by
        by_contra hn
        have hle := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp
          (show m+1 ≤ 2^j by omega)
        omega
      rw [Nat.pow_succ]
      omega
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro b _
  omega

/-- If a complete chain has no spare transcript codes, the prefix
overlap count fixes the code of every shared word. -/
theorem rigid (B cap s i : ℕ) (c p : ℕ → ℕ)
    (hi : i < B)
    (tight : cap+s = B)
    (step : ∀ j, j+1 < B → c j+p j+1 ≤ c (j+1)+p (j+1))
    (last : c (B-1) < cap) (budget : p (B-1) ≤ s) :
    c i+p i = i := by
  have segment (a n : ℕ) (valid : a+n < B) :
      c a + p a + n ≤ c (a+n) + p (a+n) := by
    induction n with
    | zero => simp
    | succ n ih =>
      specialize ih (by omega)
      have h := step (a+n) (by omega)
      rw [← Nat.add_assoc a n 1]
      omega
  have pre := segment 0 i (by omega)
  rw [Nat.zero_add] at pre
  have post := segment i (B-1-i) (by omega)
  rw [show i + (B-1-i) = B-1 by omega] at post
  omega

#print axioms aggregate
#print axioms irregular
#print axioms lastBlock
#print axioms boundary
#print axioms rigid
end WindowGlue

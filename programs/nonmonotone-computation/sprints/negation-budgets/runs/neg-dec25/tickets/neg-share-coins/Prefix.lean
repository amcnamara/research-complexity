import Std

/-!
Positive tests for a prefix of pair supports and the 27-position accounting.
The last theorem is for expectations scaled to an integer denominator.
The argument for real expectations and the minimax step are in monotone.md.
-/

namespace SelectorPrefix

variable (a b : Nat → Nat)

def seen (out : Nat → Nat) (w : Nat) : Prop :=
  ∃ e, e < w ∧ out (a e) = 1 ∧ out (b e) = 1

open Classical in
noncomputable def total (out : Nat → Nat) (r w : Nat) : Nat :=
  r + if seen a b out w then 1 else 0

theorem positive {out : Nat → Nat} (bits : ∀ i, out i ≤ 1) (r w j : Nat) :
    j + 1 ≤ total a b out r w ↔
    j + 1 ≤ r ∨ ∃ e, e < w ∧ 2*j + 1 ≤ 2*r + out (a e) ∧
                                     2*j + 1 ≤ 2*r + out (b e) := by
  unfold total
  constructor
  · intro h
    by_cases high : j + 1 ≤ r
    · exact .inl high
    right
    split at h
    · rename_i ok
      obtain ⟨e, lt, x, y⟩ := ok
      exact ⟨e, lt, by omega, by omega⟩
    · omega
  · rintro (high | ⟨e, lt, x, y⟩)
    · omega
    by_cases high : j + 1 ≤ r
    · omega
    have aa := bits (a e)
    have bb := bits (b e)
    have ok : seen a b out w := ⟨e, lt, by omega, by omega⟩
    rw [if_pos ok]
    omega

theorem increase {out : Nat → Nat} {w : Nat} (r : Nat)
    (nowA : out (a w) = 1) (nowB : out (b w) = 1)
    (unique : ∀ e, e < w → out (a e) = 1 → out (b e) = 1 → False) :
    total a b out r (w+1) = total a b out r w + 1 := by
  have yes : seen a b out (w+1) := ⟨w, by omega, nowA, nowB⟩
  have no : ¬seen a b out w := by
    rintro ⟨e, h, x, y⟩
    exact unique e h x y
  unfold total
  rw [if_pos yes, if_neg no]

theorem grows (out : Nat → Nat) (r w : Nat) :
    total a b out r w ≤ total a b out r (w+1) := by
  have step : seen a b out w → seen a b out (w+1) := by
    rintro ⟨e, lt, x, y⟩
    exact ⟨e, by omega, x, y⟩
  unfold total
  by_cases hit : seen a b out w
  · rw [if_pos hit, if_pos (step hit)]
    exact Nat.le_refl _
  · rw [if_neg hit]
    omega

theorem directed_gap {m d : Nat} (before after : Nat → Nat)
    (gain : ∀ w, w ≤ 26 → 3 * before w + 2 * m ≤ 3 * after w)
    (link : ∀ w, w < 26 → after w ≤ before (w+1) + 16 * d)
    (cap : after 26 ≤ 16 * m) :
    m ≤ 208 * d := by
  have sum : ∀ i, i ≤ 26 → (i+1) * (2*m) ≤ 3 * after i + i * (48*d) := by
    intro i
    induction i with
    | zero =>
      intro _
      have h := gain 0 (by decide)
      simp
      omega
    | succ i ih =>
      intro le
      have prev := ih (by omega)
      have step := link i (by omega)
      have next := gain (i+1) le
      rw [Nat.succ_mul (i+1) (2*m), Nat.succ_mul i (48*d)]
      omega
  have last := sum 26 (by decide)
  omega

#print axioms positive
#print axioms increase
#print axioms grows
#print axioms directed_gap

end SelectorPrefix

import Mathlib.Data.Nat.Basic

namespace MixedSelector

def label (d u z c : ℕ) : ℕ :=
  if u = 0 then c else if c = 0 then u + 1 else d + 2 + z

def conflict (d s : ℕ) : ℕ :=
  if s ≤ 1 then s else if s ≤ d + 1 then 0 else 1

def dimension (d s : ℕ) : ℕ :=
  if s ≤ 1 then 0 else if s ≤ d + 1 then s - 1 else s - d - 2

theorem recover {d u z c : ℕ} (b : c ≤ 1) (h : z ≤ u) (h' : u ≤ d) :
    let s := label d u z c
    s ≤ 2*d + 2 ∧ conflict d s = c ∧ dimension d s = (if c = 0 then u else z) := by
  dsimp [label, conflict, dimension]
  split_ifs <;> omega

theorem monotone {d u z c u' z' c' : ℕ}
    (a : u ≤ u') (b : z ≤ z') (g : c ≤ c') (h : u ≤ d) (bit : c ≤ 1) :
    label d u z c ≤ label d u' z' c' := by
  unfold label
  split_ifs <;> omega

theorem omitted {x others total j : ℕ} (eq : total = others + x)
    (flag : ℕ → Prop) (active : ∀ t, flag t ↔ t = total) :
    (∃ t, flag t ∧ t - j ≤ others) ↔ x ≤ j := by
  constructor
  · rintro ⟨t, f, low⟩
    have ht := (active t).mp f
    omega
  · intro h
    exact ⟨total, (active total).mpr rfl, by omega⟩

theorem start (rem special : ℕ) :
    let a := 7 * (rem / 7) + special
    a ≤ rem + special ∧ rem + special ≤ a + 6 := by
  dsimp
  omega

#print axioms recover
#print axioms monotone
#print axioms omitted
#print axioms start

end MixedSelector

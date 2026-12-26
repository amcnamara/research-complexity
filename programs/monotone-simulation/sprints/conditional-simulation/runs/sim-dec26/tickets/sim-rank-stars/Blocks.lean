import Mathlib.Data.Finset.Card

/-! The two-group schedule in blocks.md. The rank reads the level of
each core vertex. Every legal move advances two rows in each group. -/
namespace StarBlocks
open Finset
variable {V : Type} [DecidableEq V]

def index (keep : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | i + 1 => index keep i + if keep i then 1 else 0

/-- A and B are the active and finishing groups. U and W still have to
advance, at the lower of their respective two levels. -/
def levels (A B : Finset V) (r : ℕ) (U W : Finset V) (z : V) : ℕ :=
  if z ∈ A then (r+1)/2 + if z ∈ U then 0 else 1
  else if z ∈ B then r/2 + if z ∈ W then 0 else 1
  else 0

theorem refill (A B U : Finset V) (r : ℕ) (sep : Disjoint A B) :
    levels A B r U ∅ = levels B A (r+1) B U := by
  funext z
  by_cases a : z ∈ A
  · have b := disjoint_left.mp sep a
    simp [levels, a, b]
  by_cases b : z ∈ B
  · simp [levels, a, b]
    omega
  simp [levels, a, b]

def groups (G H A B : Finset V) : Prop :=
  (A = G ∧ B = H) ∨ (A = H ∧ B = G)

/-- Assume a legal response given sufficiently many offered rows and
room in the active level. It raises rank strictly only when needed.
The starting pending half of H can be arbitrary. -/
theorem obstruction (G H W₀ : Finset V) (t J K : ℕ) (ht : 0 < t)
    (dis : Disjoint G H) (cg : G.card = 4*t) (ch : H.card = 4*t)
    (sub : W₀ ⊆ H) (cw : W₀.card = 2*t)
    (limit : K ≤ (2*J-1)*t) (keep : ℕ → Bool) (rank : (V → ℕ) → ℕ)
    (bound : ∀ z, rank z < index keep K)
    (step : ∀ A B, groups G H A B → ∀ r l, l < t → (r+1)/2 < J →
      r*t+l < K → ∀ U W : Finset V, U ⊆ A → W ⊆ B →
      U.card + 2*l = 4*t → W.card + 2*l = 2*t →
      2*t + 2 ≤ U.card → 2 ≤ W.card →
      ∃ U' W' : Finset V, U' ⊆ U ∧ W' ⊆ W ∧
        U'.card + 2 = U.card ∧ W'.card + 2 = W.card ∧
        rank (levels A B r U W) ≤ rank (levels A B r U' W') ∧
        (keep (r*t+l) → rank (levels A B r U W) = index keep (r*t+l) →
         rank (levels A B r U W) < rank (levels A B r U' W'))) : False := by
  have inv : ∀ i ≤ K, ∃ A B r l U W,
      groups G H A B ∧ i = r*t+l ∧ l < t ∧ U ⊆ A ∧ W ⊆ B ∧
      U.card + 2*l = 4*t ∧ W.card + 2*l = 2*t ∧
      index keep i ≤ rank (levels A B r U W) := by
    intro i
    induction i with
    | zero =>
      intro _
      exact ⟨G, H, 0, 0, G, W₀, Or.inl ⟨rfl, rfl⟩, by simp, ht,
        Subset.rfl, sub, by simpa using cg, by simpa using cw, Nat.zero_le _⟩
    | succ i ih =>
      intro le
      obtain ⟨A, B, r, l, U, W, g, eq, low, sa, sb, au, bw, prev⟩ := ih (by omega)
      subst i
      have cap : r < 2*J-1 := by
        by_contra! high
        have := Nat.mul_le_mul_right t high
        omega
      obtain ⟨U', W', su, sw, du, dw, weak, strong⟩ :=
        step A B g r l low (by omega) le U W sa sb au bw (by omega) (by omega)
      have moved : index keep (r*t+l+1) ≤ rank (levels A B r U' W') := by
        rw [index]
        split
        · rename_i yes
          rcases Nat.eq_or_lt_of_le prev with hit | over
          · have := strong yes hit.symm
            omega
          omega
        omega
      have uu := su.trans sa
      have ww := sw.trans sb
      by_cases next : l+1 < t
      · exact ⟨A, B, r, l+1, U', W', g, by omega, next, uu, ww,
          by omega, by omega, moved⟩
      have facts : groups G H B A ∧ Disjoint A B ∧ B.card = 4*t := by
        rcases g with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · exact ⟨Or.inr ⟨rfl, rfl⟩, dis, ch⟩
        exact ⟨Or.inl ⟨rfl, rfl⟩, dis.symm, cg⟩
      have empty : W' = ∅ := card_eq_zero.mp (by omega)
      rw [empty, refill A B U' r facts.2.1] at moved
      exact ⟨B, A, r+1, 0, B, U', facts.1, by rw [Nat.succ_mul]; omega,
        ht, Subset.rfl, uu, by simpa using facts.2.2, by omega, moved⟩
  obtain ⟨A, B, r, _, U, W, _, _, _, _, _, _, _, high⟩ := inv K (le_refl K)
  exact Nat.not_lt_of_ge high (bound (levels A B r U W))

#print axioms refill
#print axioms obstruction
end StarBlocks

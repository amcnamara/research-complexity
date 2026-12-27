import Std

namespace StreamMasks

-- One name at a time. Positions are text ranks of completed tokens.
variable (hit : Nat → Prop) (n : Nat)

def Live (b : Nat) : Prop :=
  (∃ i, i < b ∧ hit i) ∧ (∃ j, b ≤ j ∧ j < n ∧ hit j)

def Report (l r : Nat) : Prop :=
  (Live hit n l ∨ Live hit n r) ∧ (∃ j, l ≤ j ∧ j < r ∧ hit j)

theorem outside (l r i j : Nat)
    (hi : i < n) (hj : j < n) (a : hit i) (b : hit j)
    (ins : l ≤ i ∧ i < r) (out : ¬(l ≤ j ∧ j < r)) :
    Report hit n l r := by
  refine ⟨?_, i, ins.1, ins.2, a⟩
  by_cases h : j < l
  · exact Or.inl ⟨⟨j, h, b⟩, i, ins.1, hi, a⟩
  · exact Or.inr ⟨⟨i, ins.2, a⟩, j, by omega, hj, b⟩

-- Only the child masks and the outer statuses are needed at a merge.
theorem merge (l m r : Nat) (lm : l ≤ m) (mr : m ≤ r) (rn : r ≤ n) :
    Report hit n l r ↔
    (Live hit n l ∨ Live hit n r) ∧ (Report hit n l m ∨ Report hit n m r) := by
  constructor
  · rintro ⟨active, i, li, ir, a⟩
    obtain ⟨j, jn, b, out⟩ : ∃ j, j < n ∧ hit j ∧ (j < l ∨ r ≤ j) := by
      rcases active with ⟨⟨j, h, b⟩, _⟩ | ⟨_, j, h, jn, b⟩
      · exact ⟨j, by omega, b, Or.inl h⟩
      · exact ⟨j, jn, b, Or.inr h⟩
    refine ⟨active, ?_⟩
    by_cases im : i < m
    · exact Or.inl (outside hit n l m i j (by omega) jn a b ⟨li, im⟩ (by omega))
    · exact Or.inr (outside hit n m r i j (by omega) jn a b (by omega) (by omega))
  · rintro ⟨active, (_ | _)⟩ <;> rename_i h <;>
      obtain ⟨_, i, lo, hi, a⟩ := h <;> exact ⟨active, i, by omega, by omega, a⟩

def Run (side : Nat → Bool) (v : Bool) (l r : Nat) : Prop :=
  r ≤ n ∧ ∀ i, l ≤ i → i < r → side i = v

variable (used : Nat → Nat → Prop)

def Mark (side : Nat → Bool) (v : Bool) : Prop :=
  ∃ l r, used l r ∧ Run n side v l r ∧ Report hit n l r

-- Any partition into homogeneous intervals suffices. Maximality is immaterial.
theorem split (side : Nat → Bool)
    (cover : ∀ i, i < n → ∃ l r, used l r ∧ Run n side (side i) l r ∧ l ≤ i ∧ i < r) :
    (Mark hit n used side true ∧ Mark hit n used side false) ↔
    (∃ i j, i < n ∧ j < n ∧ hit i ∧ hit j ∧ side i = true ∧ side j = false) := by
  constructor
  · rintro ⟨⟨l, r, _, ⟨rn, x⟩, _, i, li, ir, a⟩, ⟨p, q, _, ⟨qn, y⟩, _, j, pj, jq, b⟩⟩
    exact ⟨i, j, by omega, by omega, a, b, x i li ir, y j pj jq⟩
  · rintro ⟨i, j, hi, hj, a, b, u, v⟩
    obtain ⟨l, r, left, x, li, ir⟩ := cover i hi
    obtain ⟨p, q, right, y, pj, jq⟩ := cover j hj
    rw [u] at x
    rw [v] at y
    refine ⟨⟨l, r, left, x, outside hit n l r i j hi hj a b ⟨li, ir⟩ ?_⟩,
            ⟨p, q, right, y, outside hit n p q j i hj hi b a ⟨pj, jq⟩ ?_⟩⟩
    · intro h
      have eq := x.2 j h.1 h.2
      simp [v] at eq
    · intro h
      have eq := y.2 i h.1 h.2
      simp [u] at eq

#print axioms merge
#print axioms split
end StreamMasks

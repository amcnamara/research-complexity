import Std

/- Abstract implications glued at identical positive cuts. -/
namespace Blocks

variable {X : Type}
abbrev Family (X : Type) := Nat → X → Prop
def steps (D C : Family X) (m : Nat) : Prop :=
  ∀ i, i < m → ∀ x, D i x → C i x → C (i+1) x

def clip (a b : X → Prop) (C : Family X) : Family X :=
  fun i x => b x ∨ (a x ∧ C i x)

/-- Solve a block on the interval, paying only its two endpoint tests. -/
theorem interval (D C : Family X) (m : Nat) (a b : X → Prop)
    (nested : ∀ x, b x → a x)
    (first : ∀ x, C 0 x) (last : ∀ x, ¬ C m x)
    (ok : steps (fun i x => D i x ∧ a x ∧ ¬ b x) C m) :
    (∀ x, clip a b C 0 x ↔ a x) ∧
    (∀ x, clip a b C m x ↔ b x) ∧ steps D (clip a b C) m := by
  constructor
  · intro x
    exact ⟨fun h => h.elim (nested x) And.left, fun h => .inr ⟨h, first x⟩⟩
  constructor
  · intro x
    exact ⟨fun h => h.elim id (fun w => (last x w.2).elim), .inl⟩
  intro i hi x hd h
  by_cases hb : b x
  · exact .inl hb
  obtain ⟨ha, hc⟩ := Or.resolve_left h hb
  exact .inr ⟨ha, ok i hi x ⟨hd, ha, hb⟩ hc⟩

def append (m : Nat) (C E : Family X) : Family X :=
  fun i => if i < m then C i else E (i-m)

/-- The boundary between blocks uses one test on the whole cube. -/
theorem join (D C E : Family X) (m r : Nat)
    (left : steps D C m)
    (right : steps (fun i => D (m+i)) E r)
    (same : ∀ x, C m x ↔ E 0 x) :
    (∀ x, append m C E 0 x ↔ C 0 x) ∧
    (∀ x, append m C E (m+r) x ↔ E r x) ∧
    steps D (append m C E) (m+r) := by
  have hl (i : Nat) (h : i ≤ m) (x : X) : append m C E i x ↔ C i x := by
    rcases Nat.lt_or_eq_of_le h with lt | rfl
    · simp [append, lt]
    · simpa [append] using (same x).symm
  have hr (i : Nat) (x : X) : append m C E (m+i) x ↔ E i x := by
    simp [append, show ¬ m+i < m by omega, show m+i-m = i by omega]
  refine ⟨hl 0 (Nat.zero_le _), hr r, ?_⟩
  intro i hi x hd hc
  by_cases h : i < m
  · exact (hl (i+1) h x).mpr (left i h x hd ((hl i (by omega) x).mp hc))
  let j := i-m
  have eq : i = m+j := by omega
  rw [eq] at hc hd ⊢
  exact (hr (j+1) x).mpr (right j (by omega) x hd ((hr j x).mp hc))

/-- Entirely separated digit choices in two consecutive sign positions. -/
theorem gap (u v a b W d : Nat) (inc : u ≤ v) (ha : a < d) :
    u + a*W + W ≤ v + d*W + b*W := by
  have h := Nat.mul_le_mul_right W ha
  rw [Nat.succ_mul] at h
  omega

#print axioms interval
#print axioms join
#print axioms gap
end Blocks

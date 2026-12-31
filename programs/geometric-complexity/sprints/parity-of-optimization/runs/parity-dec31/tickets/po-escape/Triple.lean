import Mathlib.Tactic.Abel

/-!
A Sidon subset inside a triple sumset has at most one member.
We use only the part of uniqueness saying that the first alternative
summand has to be one of the two original summands, even for doubles.
-/

namespace EscapeTriple

variable {V : Type*} [AddCommGroup V]

def triple (A : Set V) : Set V :=
  {z | ∃ a ∈ A, ∃ b ∈ A, ∃ c ∈ A, z = a + b + c}

def inside (B C : Set V) : Prop :=
  B ⊆ C ∧ ∀ x ∈ B, ∀ y ∈ B, ∀ u ∈ C, ∀ v ∈ C, x + y = u + v → u = x ∨ u = y

private theorem pure {A B : Set V} (h : inside B (triple A)) {x : V} (hx : x ∈ B) :
    ∃ a ∈ A, x = a + a + a := by
  obtain ⟨a, ha, b, hb, c, hc, rfl⟩ := h.1 hx
  have uniq := h.2 _ hx _ hx
  have eq₁ := uniq (a+a+c) ⟨a, ha, a, ha, c, hc, rfl⟩
    (b+b+c) ⟨b, hb, b, hb, c, hc, rfl⟩ (by abel)
  have eq₂ := uniq (a+b+a) ⟨a, ha, b, hb, a, ha, rfl⟩
    (c+b+c) ⟨c, hc, b, hb, c, hc, rfl⟩ (by abel)
  have ab : a = b := add_left_cancel (add_right_cancel (eq₁.elim id id))
  have ac : a = c := add_left_cancel (eq₂.elim id id)
  exact ⟨a, ha, by rw [← ab, ← ac]⟩

theorem subsingleton {A B : Set V} (h : inside B (triple A)) :
    ∀ x ∈ B, ∀ y ∈ B, x = y := by
  intro x hx y hy
  obtain ⟨a, ha, rfl⟩ := pure h hx
  obtain ⟨b, hb, rfl⟩ := pure h hy
  have alt := h.2 _ hx _ hy (a+a+b) ⟨a, ha, a, ha, b, hb, rfl⟩
    (a+b+b) ⟨a, ha, b, hb, b, hb, rfl⟩ (by abel)
  rcases alt with h₁ | h₂
  · rw [add_left_cancel h₁]
  · have double : a+a = b+b := add_right_cancel h₂
    -- With torsion, a+a = b+b also makes the double of a+a+a ambiguous.
    have both := h.2 _ hx _ hx (a+a+b) ⟨a, ha, a, ha, b, hb, rfl⟩
      (a+a+b) ⟨a, ha, a, ha, b, hb, rfl⟩ (by
        calc
          _ = (a+a+a+a)+(a+a) := by abel
          _ = (a+a+a+a)+(b+b) := by exact congrArg ((a+a+a+a) + ·) double
          _ = _ := by abel)
    rw [add_left_cancel (both.elim id id)]

#print axioms subsingleton

end EscapeTriple

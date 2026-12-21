import Mathlib.Data.Set.Basic

namespace Intersecting

variable {ι : Type} {C : Set (ι → Bool)}
def emptyWord (ι : Type) : ι → Bool := fun _ => false

def meets (C : Set (ι → Bool)) : Prop :=
  ∀ x ∈ C, ∀ y ∈ C, x ≠ emptyWord ι → y ≠ emptyWord ι →
    ∃ i, x i = true ∧ y i = true

theorem outside (hi : meets C) {s x : ι → Bool} (hs : s ∈ C)
    (hn : s ≠ emptyWord ι) (hx : x ∈ C)
    (ho : ∀ i, x i = true → s i = false) : x = emptyWord ι := by
  by_contra h
  obtain ⟨i, h₁, h₂⟩ := hi x hx s hs h hn
  have := ho i h₁
  simp [h₂] at this

theorem inside (hi : meets C) {s x : ι → Bool} (hx : x ∈ C)
    (hy : (fun i => Bool.xor (s i) (x i)) ∈ C)
    (ho : ∀ i, x i = true → s i = true) :
    x = emptyWord ι ∨ x = s := by
  by_cases h : x = emptyWord ι
  · exact Or.inl h
  right
  have he := outside hi hx h hy (by
    intro i h₁
    cases h₂ : x i
    · rfl
    · simp [ho i h₂, h₂] at h₁)
  funext i
  have e := congrFun he i
  cases ha : x i <;> cases hb : s i <;> simp_all [emptyWord]

theorem pairRate : (4 : ℕ) * 3^5 < 4^5 := by decide
theorem smallBall : (33 : ℕ)^64 < 8 * 32^64 := by decide

#print axioms outside
#print axioms inside
#print axioms pairRate
#print axioms smallBall
end Intersecting

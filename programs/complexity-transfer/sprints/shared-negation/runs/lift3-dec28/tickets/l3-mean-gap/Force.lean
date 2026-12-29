import Mathlib.Order.Basic

/-! A cut of the recursion forcing certificates of monotone signals.
T uses positive rails at its second argument. H is the family of signals. -/
namespace CertificateScore

variable {α ι : Type*} [Preorder α]
variable (r : α → ℕ) (b : ι → ℕ) (H : ι → α → Prop)
  (T : α → (ι → Prop) → Prop) (step : α → ι → α → Prop)
  (R : α → ℕ → ℕ → Prop)

def pass (x : α) := T x fun i => ¬ H i x

def rail (x : α) (d t : ℕ) (i : ι) : Prop :=
  if d ≤ b i then t ≤ r x ∨ (¬ H i x ∧ t ≤ r x + b i)
  else ∀ y, step x i y → R y (d - b i) t

/-- The implementation uses a low clamp and a high clamp at every state. -/
def computes : Prop :=
  ∀ x d t, R x d t ↔ t ≤ r x ∨
    (t ≤ r x + d ∧ T x (rail r b H step R x d t))

theorem exact_cut
    (pos : ∀ i, 0 < b i)
    (mono : ∀ (x : α) (u v : ι → Prop), (∀ i, u i → v i) → T x u → T x v)
    (same : ∀ x i, H i x → step x i x)
    (up : ∀ x i y, step x i y → x ≤ y)
    (inc : ∀ x i y, ¬ H i x → step x i y → r x + b i ≤ r y)
    (build : computes r b H T step R)
    (increasing : ∀ x y d t, x ≤ y → R x d t → R y d t) (d : ℕ) :
    ∀ x t, R x d t ↔
      t ≤ r x + d ∧ ∀ y, x ≤ y → ¬ pass H T y → t ≤ r y := by
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro x t
    constructor
    · intro hx
      refine ⟨?_, ?_⟩
      · rcases (build x d t).mp hx with a | a
        · omega
        · exact a.1
      · intro y xy fail
        rcases (build y d t).mp (increasing x y d t xy hx) with a | a
        · exact a
        · by_contra far
          apply fail
          refine mono y _ _ ?_ a.2
          intro i hr yes
          unfold rail at hr
          split at hr
          · exact hr.elim far (fun e => e.1 yes)
          · have sub : d - b i < d := by have := pos i; omega
            have m := (ih (d-b i) sub y t).mp (hr y (same y i yes))
            exact far (m.2 y le_rfl fail)
    · rintro ⟨cap, safe⟩
      apply (build x d t).mpr
      by_cases low : t ≤ r x
      · exact Or.inl low
      have ok : pass H T x := by
        by_contra h
        exact low (safe x le_rfl h)
      refine Or.inr ⟨cap, mono x _ _ ?_ ok⟩
      intro i off
      unfold rail
      split
      · exact Or.inr ⟨off, by omega⟩
      · intro y hy
        have sub : d - b i < d := by have := pos i; omega
        apply (ih (d-b i) sub y t).mpr
        have := inc x i y off hy
        exact ⟨by omega, fun z yz => safe z (le_trans (up x i y hy) yz)⟩

#print axioms exact_cut
end CertificateScore

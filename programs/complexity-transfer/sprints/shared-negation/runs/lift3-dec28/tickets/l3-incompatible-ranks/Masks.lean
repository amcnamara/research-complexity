import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace SharedMasks
variable {P : Type}

def saturate (x : Set P) (faces : ℕ → Set P) (j : ℕ) (e : ℕ) : Set P :=
  x ∪ {p | ∃ i, i ≤ j ∧ i % 2 = e ∧ p ∈ faces i}

theorem growing {x y : Set P} {faces : ℕ → Set P} {j k e : ℕ}
    (sub : x ⊆ y) (time : j ≤ k) :
    saturate x faces j e ⊆ saturate y faces k e := by
  rintro p (h|⟨i,hi,hp,hm⟩)
  · exact Or.inl (sub h)
  · exact Or.inr ⟨i,le_trans hi time,hp,hm⟩

theorem select (x : Set P) (faces : ℕ → Set P) (j : ℕ)
    (past : ∀ i, i + 2 ≤ j → faces i ⊆ x) :
    saturate x faces j (j%2) = x ∪ faces j := by
  ext p
  constructor
  · rintro (h|⟨i,hi,hp,hm⟩)
    · exact Or.inl h
    by_cases eq : i = j
    · exact Or.inr (eq ▸ hm)
    exact Or.inl (past i (by omega) hm)
  · rintro (h|h)
    · exact Or.inl h
    exact Or.inr ⟨j,le_rfl,rfl,h⟩

/-- A strict record change charges the phase, original observation
or one of the two cumulative saturations. -/
theorem charge {A B : Type} [DecidableEq A] [DecidableEq B]
    (control : ℕ → A → A → A → B)
    (p q : ℕ) (x y z u v w : A) (inc : p ≤ q) :
    (if control p x y z = control q u v w then 0 else 1 : ℕ) ≤
      (q-p) + (if x = u then 0 else 1) +
      (if y = v then 0 else 1) + (if z = w then 0 else 1) := by
  by_cases ex : x = u
  · by_cases ey : y = v
    · by_cases ez : z = w
      · by_cases ep : p = q
        · simp [ex,ey,ez,ep]
        · split <;> omega
      · rw [if_neg ez]
        split <;> omega
    · rw [if_neg ey]
      split <;> omega
  · rw [if_neg ex]
    split <;> omega

#print axioms growing
#print axioms select
#print axioms charge
end SharedMasks

import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.BigOperators

/- One common support rule couples two different splice matrices.
   The second matrix can be padded with zero columns (j,j). -/
namespace SupportOverlap

structure Cover {X Y : Type} (M : X → Y → Prop) (R : Type) where
  row : R → X → Prop
  col : R → Y → Prop
  hit : ∀ x y, M x y → ∃ r, row r x ∧ col r y
  sound : ∀ r x y, row r x → col r y → M x y

variable {I R S : Type} {A : I → I → Prop} {B : I → (I × I) → Prop}

theorem coupled [Fintype I] [Fintype R] [Fintype S]
    (c : Cover A R) (e : Cover B S)
    (diag : ∀ u, A u u)
    (sync : ∀ u v, u ≠ v → A u v → B u (u, v))
    (cross : ∀ w u v, w ≠ u → u ≠ v → ¬B w (u, v)) :
    Fintype.card I ≤ Fintype.card R + Fintype.card S := by
  classical
  let D (u : I) := ∃ v, u ≠ v ∧ A u v
  let paid (u : I) : R ⊕ S → Prop
    | .inl r => ¬D u ∧ c.row r u ∧ c.col r u
    | .inr s => e.row s u ∧ ∃ v, u ≠ v ∧ e.col s (u, v)
  have existsPay (u : I) : ∃ p, paid u p := by
    by_cases h : D u
    · obtain ⟨v, huv, a⟩ := h
      obtain ⟨s, hs, ht⟩ := e.hit _ _ (sync u v huv a)
      exact ⟨.inr s, hs, v, huv, ht⟩
    · obtain ⟨r, hr, ht⟩ := c.hit _ _ (diag u)
      exact ⟨.inl r, h, hr, ht⟩
  have uniquePay (u v : I) (p : R ⊕ S) (hu : paid u p) (hv : paid v p) : u = v := by
    by_contra ne
    cases p with
    | inl r =>
      exact hu.1 ⟨v, ne, c.sound r u v hu.2.1 hv.2.2⟩
    | inr s =>
      obtain ⟨z, hz, hc⟩ := hv.2
      exact cross u v z ne hz (e.sound s u (v,z) hu.1 hc)
  let pay := fun u => Classical.choose (existsPay u)
  have hp (u) : paid u (pay u) := Classical.choose_spec (existsPay u)
  have inj : Function.Injective pay := by
    intro u v heq
    exact uniquePay u v (pay v) (heq ▸ hp u) (hp v)
  simpa only [Fintype.card_sum] using Fintype.card_le_of_injective pay inj

abbrev Word (k : ℕ) := Fin k → Bool

theorem binary {k : ℕ} {M : Word k → Word k → Prop}
    {N : Word k → (Word k × Word k) → Prop} [Fintype R] [Fintype S]
    (c : Cover M R) (e : Cover N S)
    (diag : ∀ u, M u u)
    (sync : ∀ u v, u ≠ v → M u v → N u (u, v))
    (cross : ∀ w u v, w ≠ u → u ≠ v → ¬N w (u,v)) :
    2 ^ k ≤ Fintype.card R + Fintype.card S := by
  simpa [Word, Fintype.card_fun] using coupled c e diag sync cross

end SupportOverlap
#print axioms SupportOverlap.coupled
#print axioms SupportOverlap.binary

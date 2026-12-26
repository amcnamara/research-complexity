import Mathlib.Data.Finset.Card

/- Signed domination for every fixed copy and preservation of a selected proof.
   A proposition records that a bit is high. All copies use the same rail
   wherever a physical input occurs. -/
namespace NegativeRails

variable {I E : Type} (u : I → E) (base R : E → Prop)

def high (x J : I → Prop) (e : E) : Prop :=
  base e ∨ ∃ i, u i = e ∧ x i ∧ ¬ J i

def neg (J : I → Prop) (e : E) : Prop :=
  ¬ base e ∧ ¬ R e ∧ ∀ i, u i = e → J i

def actual (x : I → Prop) (e : E) : Prop :=
  base e ∨ ∃ i, u i = e ∧ x i

def conflict (T : E → Prop) (i : I) : Prop := T (u i)

def Positive (H : (E → Prop) → (E → Prop) → Prop) : Prop :=
  ∀ p n p' n', (∀ e, p e → p' e) → (∀ e, n e → n' e) → H p n → H p' n'

variable {H : (E → Prop) → (E → Prop) → Prop}

theorem sound (mono : Positive H) (x J : I → Prop)
    (fill : E → Prop) (reserve : ∀ e, fill e → R e)
    (reject : ¬ H (fun e => high u base x J e ∨ fill e)
                   (fun e => ¬ (high u base x J e ∨ fill e))) :
    ¬ H (high u base x J) (neg u base R J) := by
  intro yes
  apply reject
  refine mono _ _ _ _ (fun _ h => Or.inl h) ?_ yes
  rintro e ⟨off, away, fixed⟩ (old | added)
  · rcases old with he | ⟨i, hi, _, live⟩
    · exact off he
    · exact live (fixed i hi)
  · exact away (reserve e added)

theorem preserve (mono : Positive H) (x : I → Prop) (T : E → Prop)
    (proof : H (actual u base x) T)
    (genuine : ∀ e, T e → ¬ actual u base x e)
    (miss : ∀ e, T e → ¬ R e) :
    (∀ i, x i → ¬ conflict u T i) ∧
    H (high u base x (conflict u T)) (neg u base R (conflict u T)) := by
  have outside : ∀ i, x i → ¬ conflict u T i := by
    intro i hi ht
    exact genuine (u i) ht (.inr ⟨i, rfl, hi⟩)
  refine ⟨outside, mono _ _ _ _ ?_ ?_ proof⟩
  · rintro e (he | ⟨i, eq, hi⟩)
    · exact .inl he
    · exact .inr ⟨i, eq, hi, outside i hi⟩
  · intro e ht
    refine ⟨fun h => genuine e ht (.inl h), miss e ht, ?_⟩
    intro i hi
    unfold conflict
    exact hi.symm ▸ ht

theorem fillExists (pool : Finset E) (r a g j : ℕ)
    (capacity : r ≤ pool.card) (within : a + g ≤ r) (data : j ≤ a + g) :
    ∃ fill ⊆ pool, j + fill.card = a + g := by
  obtain ⟨s, hs, cnt⟩ := Finset.exists_subset_card_eq
    (s := pool) (n := a + g - j) (by omega)
  exact ⟨s, hs, by omega⟩

#print axioms sound
#print axioms preserve
#print axioms fillExists
end NegativeRails

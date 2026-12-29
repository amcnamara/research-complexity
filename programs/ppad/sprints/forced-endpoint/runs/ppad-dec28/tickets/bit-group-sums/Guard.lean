import Std

/- Consequences of the distance and intersection hypotheses in guards.md.
   An edit predicate can refer to arbitrary wire positions. -/
namespace ReadGuard

variable {M I : Type}

def plus (f g : I → Bool) (i : I) := f i ^^ g i

theorem twoParents (E : M → I → Bool) (add : M → M → M)
    (closed : ∀ x y, E (add x y) = plus (E x) (E y))
    (edits : I → Prop)
    (hit : ∀ u v, (∃ i, E u i = true) → (∃ i, E v i = true) →
      ∃ i, ¬ edits i ∧ E u i = true ∧ E v i = true)
    (injective : ∀ x y, (∀ i, E x i = E y i) → x = y)
    (a b x : M)
    (copy : ∀ i, ¬ edits i → E x i = E a i ∨ E x i = E b i) :
    x = a ∨ x = b := by
  have nonzero (u : M) (hne : x ≠ u) : ∃ i, E (add x u) i = true := by
    apply Classical.byContradiction
    intro h
    apply hne
    apply injective
    intro i
    have hbit : E (add x u) i ≠ true := fun a => h ⟨i, a⟩
    rw [closed, plus] at hbit
    revert hbit
    cases E x i <;> cases E u i <;> decide
  by_cases ha : x = a
  · exact .inl ha
  by_cases hb : x = b
  · exact .inr hb
  obtain ⟨i, ho, hx, hy⟩ := hit _ _ (nonzero a ha) (nonzero b hb)
  rw [closed, plus] at hx hy
  rcases copy i ho with h | h
  · simp [h] at hx
  · simp [h] at hy

theorem threeParents (a b c : I → Bool) (i : I) :
    plus (plus a b) c i = a i ∨ plus (plus a b) c i = b i ∨
    plus (plus a b) c i = c i := by
  unfold plus
  cases a i <;> cases b i <;> cases c i <;> decide

/-- Each local test meeting the interior has support in the closed ball.
    A difference confined to that ball must be zero by distance. -/
theorem rim {J : Type} (inside ball : I → Prop) (sub : ∀ i, inside i → ball i)
    (scope : J → I → Prop)
    (near : ∀ j i, scope j i → inside i → ∀ k, scope j k → ball k)
    (ok : J → (I → Bool) → Prop)
    (locality : ∀ j x y, (∀ i, scope j i → x i = y i) → ok j x → ok j y)
    (dist : ∀ x y, (∀ j, ok j x) → (∀ j, ok j y) →
      (∀ i, ¬ ball i → x i = y i) → ∀ i, x i = y i)
    (x y : I → Bool) (hx : ∀ j, ok j x) (hy : ∀ j, ok j y)
    (same : ∀ i, ball i → ¬ inside i → x i = y i) :
    ∀ i, inside i → x i = y i := by
  classical
  let z := fun i => if inside i then x i else y i
  have hz (j : J) : ok j z := by
    by_cases h : ∃ i, scope j i ∧ inside i
    · obtain ⟨i, hs, hi⟩ := h
      apply locality j x z _ (hx j)
      intro k hk
      by_cases hin : inside k
      · simp [z, hin]
      · simpa [z, hin] using same k (near j i hs hi k hk) hin
    · apply locality j y z _ (hy j)
      intro k hk
      have hn : ¬ inside k := fun a => h ⟨k, hk, a⟩
      simp [z, hn]
  have ext (i : I) (h : ¬ ball i) : z i = y i := by
    have hn : ¬ inside i := fun a => h (sub i a)
    simp [z, hn]
  intro i hi
  simpa [z, hi] using dist z y hz hy ext i

#print axioms twoParents
#print axioms threeParents
#print axioms rim

end ReadGuard

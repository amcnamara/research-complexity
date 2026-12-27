import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Two finite counting steps for simultaneous Boolean observations. -/

namespace FourReview

open Finset

/-- If every tuple in a large set has a common witness, some fixed witness
succeeds often. Witnesses are allowed to depend on the entire tuple. -/
theorem frequent {X J : Type} (r m : ℕ) (patterns : Finset J) (good : J → Finset X)
    (tuples : Finset (Fin r → X))
    (covered : ∀ x ∈ tuples, ∃ j ∈ patterns, ∀ i, x i ∈ good j)
    (many : patterns.card * m ^ r < tuples.card) :
    ∃ j ∈ patterns, m < (good j).card := by
  classical
  by_contra! h
  let boxes := fun j => Fintype.piFinset (fun _ : Fin r => good j)
  have sub : tuples ⊆ patterns.biUnion boxes := by
    intro x hx
    obtain ⟨j, hj, all⟩ := covered x hx
    exact mem_biUnion.mpr ⟨j, hj, Fintype.mem_piFinset.mpr all⟩
  apply many.not_le
  refine (card_le_card sub).trans (card_biUnion_le_card_mul patterns boxes _ ?_)
  intro j hj
  simp only [boxes, Fintype.card_piFinset, prod_const, card_univ, Fintype.card_fin]
  exact Nat.pow_le_pow_left (h j hj) r

variable {I J R : Type} [DecidableEq I]

def flip (x : I → Bool) (s : Finset I) : I → Bool :=
  fun i => if i ∈ s then !(x i) else x i

theorem recover (x : I → Bool) : Function.Injective (flip x) := by
  intro s t h
  ext i
  have eq := congrFun h i
  cases hi : x i <;> simpa [flip, hi] using eq

/-- When each reader meets at most one changed block, agreement for one
block at a time gives agreement for every union at the same input. -/
theorem joint (x : I → Bool) (obs : R → (I → Bool) → Bool)
    (pins : R → Finset I) (D : J → Finset I)
    (reads : ∀ r a b, (∀ i ∈ pins r, a i = b i) → obs r a = obs r b)
    (separate : ∀ r j k i l, i ∈ pins r → l ∈ pins r → i ∈ D j → l ∈ D k → j = k)
    (one : ∀ r j, obs r (flip x (D j)) = obs r x)
    (s : Finset J) (r : R) :
    obs r (flip x (s.biUnion D)) = obs r x := by
  classical
  by_cases h : ∃ i ∈ pins r, i ∈ s.biUnion D
  · obtain ⟨i, hi, hu⟩ := h
    obtain ⟨j, hj, hij⟩ := mem_biUnion.mp hu
    refine Eq.trans (reads r _ (flip x (D j)) ?_) (one r j)
    intro l hl
    have eq : l ∈ s.biUnion D ↔ l ∈ D j := by
      constructor
      · intro hb
        obtain ⟨k, _, hlk⟩ := mem_biUnion.mp hb
        rwa [separate r j k i l hi hl hij hlk]
      · exact fun hb => mem_biUnion.mpr ⟨j, hj, hb⟩
    simp only [flip, eq]
  · apply reads
    intro i hi
    have hn : i ∉ s.biUnion D := fun hu => h ⟨i, hi, hu⟩
    simp [flip, hn]

/-- The decoder can be arbitrary. Only closure of the accepted fiber of
this input is needed. Disjoint nonempty blocks encode their selection. -/
theorem many_positive (x : I → Bool) (Y : Finset (I → Bool))
    (obs : R → (I → Bool) → Bool) (pins : R → Finset I)
    (D : J → Finset I) (pool : Finset J)
    (reads : ∀ r a b, (∀ i ∈ pins r, a i = b i) → obs r a = obs r b)
    (separate : ∀ r j k i l, i ∈ pins r → l ∈ pins r → i ∈ D j → l ∈ D k → j = k)
    (one : ∀ r j, obs r (flip x (D j)) = obs r x)
    (accept : ∀ y, (∀ r, obs r y = obs r x) → y ∈ Y)
    (pos : ∀ j, (D j).Nonempty)
    (apart : ∀ j k, j ≠ k → Disjoint (D j) (D k)) :
    2 ^ pool.card ≤ Y.card := by
  classical
  have sub (s t : Finset J) (eq : s.biUnion D = t.biUnion D) : s ⊆ t := by
    intro j hj
    obtain ⟨i, hi⟩ := pos j
    have h : i ∈ s.biUnion D := mem_biUnion.mpr ⟨j, hj, hi⟩
    rw [eq] at h
    obtain ⟨k, hk, hik⟩ := mem_biUnion.mp h
    have same : j = k := by
      by_contra ne
      exact Finset.disjoint_left.mp (apart _ _ ne) hi hik
    exact same.symm ▸ hk
  rw [← card_powerset]
  apply card_le_card_of_injOn (fun s => flip x (s.biUnion D))
  · intro s _
    exact accept _ (joint x obs pins D reads separate one s)
  · intro s _ t _ eq
    have h := recover x eq
    exact Subset.antisymm (sub s t h) (sub t s h.symm)

#print axioms frequent
#print axioms joint
#print axioms many_positive

end FourReview

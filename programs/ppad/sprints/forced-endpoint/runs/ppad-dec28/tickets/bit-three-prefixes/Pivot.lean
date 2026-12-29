import Std

/-!
A support reports existence, with no labels or multiplicities. The words
may repeat on the observed coordinates. A star pins a nonempty side whose
bits are forced, and every family giving the same replies contains that word.
-/
namespace ThreePrefixes

variable {I : Type}

def sees (x : Fin 3 → I → Bool) (p i : I) (a t : Bool) : Prop :=
  ∃ j, x j p = a ∧ x j i = t

def pinned (Q : I → Bool → Bool → Prop) (a : Bool) (z : I → Bool) : Prop :=
  ∀ i t, Q i a t ↔ t = z i

theorem lone (f : Fin 3 → Bool) (h : ∃ j k, f j ≠ f k) :
    ∃ u, ∀ v, f v = f u → v = u := by
  have split (v : Fin 3) : v = 0 ∨ v = 1 ∨ v = 2 := by omega
  by_cases a : f 0 = f 1
  · have b : f 0 ≠ f 2 := by
      intro e
      have same (i : Fin 3) : f i = f 0 := by
        rcases split i with rfl | rfl | rfl <;> simp [a.symm, e.symm]
      obtain ⟨j, k, n⟩ := h
      exact n ((same j).trans (same k).symm)
    refine ⟨2, ?_⟩
    intro i
    rcases split i with rfl | rfl | rfl <;> simp [a.symm, b]
  · by_cases b : f 0 = f 2
    · refine ⟨1, ?_⟩
      intro i
      rcases split i with rfl | rfl | rfl <;> simp [b.symm, a]
    · refine ⟨0, ?_⟩
      intro i
      rcases split i with rfl | rfl | rfl <;> simp [Ne.symm a, Ne.symm b]

theorem some_pin (x : Fin 3 → I → Bool) (p : I) (h : ∃ j k, x j p ≠ x k p) :
    ∃ a z, pinned (sees x p) a z := by
  obtain ⟨u, hu⟩ := lone (fun r => x r p) h
  refine ⟨x u p, x u, ?_⟩
  intro i t
  constructor
  · rintro ⟨v, hv, ht⟩
    rw [hu v hv] at ht
    exact ht.symm
  · intro ht
    exact ⟨u, rfl, ht.symm⟩

theorem sound_pin {x : Fin 3 → I → Bool} {p : I} {a : Bool} {z : I → Bool}
    (h : pinned (sees x p) a z) : ∃ u, x u = z := by
  obtain ⟨u, hu, _⟩ := (h p (z p)).mpr rfl
  exact ⟨u, funext fun i => (h i (x u i)).mp ⟨u, hu, rfl⟩⟩

theorem common_word (x : Fin 3 → I → Bool) (p : I) (h : ∃ j k, x j p ≠ x k p) :
    ∃ z, ∀ y : Fin 3 → I → Bool, sees y p = sees x p → ∃ u, y u = z := by
  obtain ⟨a, z, hz⟩ := some_pin x p h
  refine ⟨z, fun y he => sound_pin (p := p) (a := a) ?_⟩
  rw [he]
  exact hz

def mixed (x : Fin 3 → I → Bool) (i j : I) : Prop :=
  ∃ u, x u i = false ∧ x u j = true

theorem mixed_eq (x : Fin 3 → I → Bool) (i j : I) :
    (¬mixed x i j ∧ ¬mixed x j i) ↔ ∀ u, x u i = x u j := by
  constructor
  · rintro ⟨a, b⟩ u
    cases h : x u i <;> cases e : x u j
    · rfl
    · exact False.elim (a ⟨u, h, e⟩)
    · exact False.elim (b ⟨u, e, h⟩)
    · rfl
  · intro h
    constructor
    · rintro ⟨u, a, b⟩
      have e := h u
      simp [a,b] at e
    · rintro ⟨u, a, b⟩
      have e := h u
      simp [a,b] at e

theorem list_covers (x : Fin 3 → I → Bool) (label : I → Fin 8)
    (h : ∀ i j, label i = label j → ¬mixed x i j ∧ ¬mixed x j i) (u : Fin 3) :
    ∃ f : Fin 8 → Bool, ∀ i, f (label i) = x u i := by
  classical
  refine ⟨fun k => decide (∃ j, label j = k ∧ x u j = true), ?_⟩
  intro i
  change decide (∃ j, label j = label i ∧ x u j = true) = x u i
  cases e : x u i
  · have no : ¬ ∃ j, label j = label i ∧ x u j = true := by
      rintro ⟨j, hj, ej⟩
      have eq := (mixed_eq x i j).mp (h i j hj.symm) u
      simp [e, ej] at eq
    exact decide_eq_false no
  · exact decide_eq_true ⟨i, rfl, e⟩

#print axioms common_word
#print axioms list_covers
end ThreePrefixes

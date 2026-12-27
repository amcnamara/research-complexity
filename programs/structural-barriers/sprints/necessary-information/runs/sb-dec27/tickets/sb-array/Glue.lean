import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Data.Set.Function

/-!
Common array from simultaneous lifts modulo a shift space.
No linear structure is imposed on the residual arrays. The row type is B × S.
The existence of the shift map C and the lifting hypothesis is separate.
-/
namespace ArrayGlue

variable {X J A B S : Type} [AddCommGroup A] [AddCommGroup S]

def Covers {I : Type} (rows : I → X → A) (e : Set X) : Prop :=
  ∀ v : X → A, ∃ i, Set.EqOn (rows i) v e

/-- R indexes residual patterns, P representatives of shifts on each core.
The same set B supplies the requisite pairs in each cluster. -/
theorem glue [Nonempty B] (C : S →+ (X → A))
    (U core : J → Set X) (edges : J → Set (Set X)) (small : Set (Set X))
    (inside : ∀ j, ∀ e ∈ edges j, e ⊆ U j)
    (lift : ∀ f : J → X → A, ∃ w : X → A, ∀ j, ∃ s, Set.EqOn (w + C s) (f j) (U j))
    (tiny : ∀ e ∈ small, Covers C e)
    (P R : J → Type)
    (slots : ∀ j, B → P j × R j) (onto : ∀ j, Function.Surjective (slots j))
    (offset : ∀ j, P j → X → A)
    (split : ∀ j (v : X → A), ∃ p s, Set.EqOn (offset j p + C s) v (core j))
    (localRows : ∀ j, R j → X → A)
    (residual : ∀ j, ∀ e ∈ edges j, Covers (localRows j) (e \ core j)) :
    ∃ rows : B × S → X → A,
      (∀ j, ∀ e ∈ edges j, Covers rows e) ∧ (∀ e ∈ small, Covers rows e) := by
  classical
  let f (i : B) (j : J) (x : X) :=
    if x ∈ core j then offset j (slots j i).1 x else localRows j (slots j i).2 x
  choose w hw using fun i => lift (f i)
  refine ⟨fun pair => w pair.1 + C pair.2, ?_, ?_⟩
  · intro j e he v
    obtain ⟨p, s, hs⟩ := split j v
    obtain ⟨r, hr⟩ := residual j e he (v - C s)
    obtain ⟨i, hi⟩ := onto j (p, r)
    obtain ⟨a, ha⟩ := hw i j
    refine ⟨(i, a + s), ?_⟩
    intro x hx
    change (w i + C (a + s)) x = v x
    rw [map_add, ← add_assoc, Pi.add_apply, ha (inside j e he hx)]
    by_cases h : x ∈ core j
    · simpa [f, h, hi] using hs h
    · have hx' : localRows j r x = v x - C s x := hr ⟨hx, h⟩
      simp [f, h, hi, hx']
  · intro e he v
    obtain ⟨i⟩ := ‹Nonempty B›
    obtain ⟨s, hs⟩ := tiny e he (v - w i)
    refine ⟨(i, s), ?_⟩
    intro x hx
    change (w i + C s) x = v x
    rw [Pi.add_apply, hs hx, Pi.sub_apply, add_comm, sub_add_cancel]

#print axioms glue
end ArrayGlue

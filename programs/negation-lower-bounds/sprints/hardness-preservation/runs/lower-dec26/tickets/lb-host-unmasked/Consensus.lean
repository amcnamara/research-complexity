import Std

/-!
Independent branches may find different local witnesses. If every
group has at most one, the clauses refer to a common tuple.
-/
namespace Unmasked.Consensus

variable {I A C J : Type}

def Works (live : I → A → Prop) (x : I → A) :=
  ∀ i, live i (x i)

def Term (atom : C → J → (I → A) → Prop) (x : I → A) :=
  ∀ c, ∃ j, atom c j x

/-- Local queries to one group can all be extended to complete tuples
by the existence guards. -/
theorem extend (live : I → A → Prop) (guard : ∀ i, ∃ a, live i a)
    (i : I) (a : A) (hit : live i a) :
    ∃ x, Works live x ∧ x i = a := by
  classical
  let x := fun j => if j = i then a else (guard j).choose
  refine ⟨x, ?_, by simp [x]⟩
  intro j
  by_cases h : j = i
  · subst j
    simpa [x] using hit
  · simpa [x, h] using (guard j).choose_spec

/-- One guard per group and an independent existential choice inside
each clause are equivalent to one common witness when locally unique. -/
theorem common (live : I → A → Prop) (atom : C → J → (I → A) → Prop)
    (unique : ∀ i a b, live i a → live i b → a = b) :
    ((∀ i, ∃ a, live i a) ∧
      (∀ c, ∃ j x, Works live x ∧ atom c j x)) ↔
      (∃ x, Works live x ∧ Term atom x) := by
  constructor
  · rintro ⟨guard, clauses⟩
    let x := fun i => (guard i).choose
    have hx : Works live x := fun i => (guard i).choose_spec
    refine ⟨x, hx, ?_⟩
    intro c
    obtain ⟨j, y, hy, h⟩ := clauses c
    have same : y = x := funext (fun i => unique i _ _ (hy i) (hx i))
    exact ⟨j, same ▸ h⟩
  · rintro ⟨x, hx, ht⟩
    refine ⟨fun i => ⟨x i, hx i⟩, ?_⟩
    intro c
    obtain ⟨j, h⟩ := ht c
    exact ⟨j, x, hx, h⟩

theorem localExcess {localSize localNeed restSize restNeed d : Nat}
    (bound : localSize + restSize ≤ localNeed + restNeed + d)
    (others : restNeed ≤ restSize) :
    localSize ≤ localNeed + d := by omega

/-- Cancellation leaves at most 2d disputed coordinates in one group. -/
theorem distance {both left right leftover target total d : Nat}
    (a : both + left = target) (b : both + right = target)
    (sizes : both + left + right + leftover = total) (window : total ≤ target + d) :
    left + right ≤ 2*d := by omega

theorem odd (w d i h : Nat) (pos : 0 < d) (binary : h ≤ 1) :
    (2*(w/d) + h ≥ 2*i + 1) ↔
    (w ≥ (i+1)*d ∨ (i*d ≤ w ∧ w < (i+1)*d ∧ h = 1)) := by
  have a := Nat.le_div_iff_mul_le pos (x := i) (y := w)
  have b := Nat.le_div_iff_mul_le pos (x := i+1) (y := w)
  omega

#print axioms extend
#print axioms common
#print axioms localExcess
#print axioms distance
#print axioms odd
end Unmasked.Consensus

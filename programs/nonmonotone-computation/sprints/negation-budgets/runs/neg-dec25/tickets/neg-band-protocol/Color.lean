import Std.Tactic

/-! Local dispatch on a color and the Boolean threshold guard of (12). -/
namespace Colored
variable {I C : Type}
abbrev Word (I : Type) := I → Prop

def erased (R : Word I) (color : I → C) (used : Word C) (i : I) : Prop :=
  R i ∧ used (color i)
def clear (R : Word I) (color : I → C) (used : Word C) (y : Word I) (i : I) : Prop :=
  y i ∧ ¬ erased R color used i

structure Guard (R : Word I) (color : I → C) (used : Word C) (x y : Word I) : Prop where
  unique : ∀ i j, R i → y i → R j → y j → color i = color j → i = j
  occupied : ∀ c, used c → ∃ j, R j ∧ y j ∧ color j = c
  safe : ∀ j, erased R color used j → ¬ x j

def add (used : Word C) (c : C) : Word C := fun d => used d ∨ d = c

-- The decision between the two outcomes uses only Alice's word and public data.
theorem dispatch {R : Word I} {color : I → C} {used : Word C} {x y : Word I}
    (g : Guard R color used x y) (i : I) (pool : R i)
    (back : clear R color used y i) (hx : ¬ x i) :
    (∃ j, R j ∧ color j = color i ∧ x j ∧ ¬ y j) ∨
    (¬ used (color i) ∧ Guard R color (add used (color i)) x y ∧
      ∀ j, clear R color (add used (color i)) y j ↔ clear R color used y j ∧ j ≠ i) := by
  by_cases hit : ∃ j, R j ∧ color j = color i ∧ x j
  · obtain ⟨j, rj, eq, xj⟩ := hit
    refine Or.inl ⟨j,rj,eq,xj,fun yj => ?_⟩
    have ji := g.unique j i rj yj pool back.1 eq
    exact hx (ji ▸ xj)
  · refine Or.inr ⟨fun hu => back.2 ⟨pool,hu⟩, ⟨g.unique,?_,?_⟩, ?_⟩
    · intro c hc
      rcases hc with old | eq
      · exact g.occupied c old
      · exact ⟨i,pool,back.1,eq.symm⟩
    · intro j h xj
      rcases h with ⟨rj,old|eq⟩
      · exact g.safe _ ⟨rj,old⟩ xj
      · exact hit ⟨j,rj,eq,xj⟩
    · intro j
      constructor
      · rintro ⟨yj, keep⟩
        refine ⟨⟨yj,fun h => keep ⟨h.1,Or.inl h.2⟩⟩, ?_⟩
        intro eq
        subst j
        exact keep ⟨pool,Or.inr rfl⟩
      · rintro ⟨⟨yj,old⟩,neq⟩
        refine ⟨yj,fun h => ?_⟩
        rcases h with ⟨rj,prev|eq⟩
        · exact old ⟨rj,prev⟩
        · exact neq (g.unique j i rj yj pool back.1 eq)

def factor (w j : Nat) (bit : Prop) : Prop :=
  j ≤ w ∧ (bit ∨ j+1 ≤ w) ∧ ¬ j+1 ≤ w

theorem unique_factor (w j : Nat) (bit : Prop) :
    factor w j bit ↔ j = w ∧ bit := by
  unfold factor
  constructor
  · rintro ⟨h,mid,top⟩
    exact ⟨by omega, mid.resolve_right top⟩
  · rintro ⟨rfl,h⟩
    exact ⟨by omega,Or.inl h,by omega⟩

-- At Bob's larger count both positive factors pass and the negative one fails.
theorem forced {w z j : Nat} (a : factor w j True) (less : w < z) :
    j ≤ z ∧ (False ∨ j+1 ≤ z) ∧ ¬ (¬ j+1 ≤ z) := by
  have eq := ((unique_factor w j True).mp a).1
  exact ⟨by omega, Or.inr (by omega), by omega⟩

#print axioms dispatch
#print axioms unique_factor
#print axioms forced
end Colored

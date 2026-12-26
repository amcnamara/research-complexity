import Std

/- Contexts of one shared lower gate in masks.md. The syntactic assertion
   that all nonempty contexts are avoidance tests is an input here. -/
namespace Masks

variable {I X Y : Type}

def Accept (A S : I → Prop) := ∀ i, S i → ¬ A i

theorem separate (A S T : I → Prop) :
    Accept A (fun i => S i ∨ T i) ↔ Accept A S ∧ Accept A T := by
  constructor
  · exact fun h => ⟨fun i s => h i (.inl s), fun i t => h i (.inr t)⟩
  · rintro ⟨l,r⟩ i (s|t)
    · exact l i s
    · exact r i t

/-- A relation at one parent query with independent restrictions. The
    cover hypotheses are prime descent on a column with a fixed sibling. -/
theorem passes (rel : X → Y → Prop) (L : X → Prop) (R : Y → Prop)
    (primeL : (X → Prop) → Prop) (primeR : (Y → Prop) → Prop)
    (rect : ∀ x y, rel x y ↔ L x ∧ R y)
    (coverL : ∀ x y, rel x y →
      ∃ l, primeL l ∧ l x ∧ ∀ x', l x' → rel x' y)
    (coverR : ∀ x y, rel x y →
      ∃ r, primeR r ∧ r y ∧ ∀ y', r y' → rel x y') (x : X) (y : Y) :
    rel x y ↔ ∃ l r, primeL l ∧ primeR r ∧ l x ∧ r y ∧
       ∀ u v, l u → r v → rel u v := by
  constructor
  · intro h
    obtain ⟨l, pl, lx, lc⟩ := coverL x y h
    obtain ⟨r, pr, ry, rc⟩ := coverR x y h
    exact ⟨l,r,pl,pr,lx,ry,fun u v hu hv => (rect u v).mpr
      ⟨((rect u y).mp (lc u hu)).1, ((rect x v).mp (rc v hv)).2⟩⟩
  · rintro ⟨l,r,_,_,lx,ry,ok⟩
    exact ok _ _ lx ry

/-- For a threshold gate, "test" is supplied by an a-set disjoint
    from the competing mask B and containing the indicated coordinate.
    A is an erased set of maximum cardinality. -/
theorem minimal (use : X → I → Prop) (legal : (I → Prop) → Prop)
    (A : I → Prop)
    (maximal : ∀ B, legal B → (∀ i, A i → B i) → ∀ i, B i → A i)
    (test : ∀ B, legal B → ∀ i, ¬B i → ∃ x, use x i ∧ Accept B (use x))
    (B : I → Prop) (ok : legal B)
    (contained : ∀ x, Accept B (use x) → Accept A (use x)) :
    ∀ x, Accept A (use x) → Accept B (use x) := by
  have incl : ∀ i, A i → B i := by
    intro i hi
    exact Classical.byContradiction fun miss => by
      obtain ⟨x, hx, yes⟩ := test B ok i miss
      exact contained x yes i hx hi
  exact fun x hx i present hi => hx i present (maximal B ok incl i hi)

#print axioms separate
#print axioms passes
#print axioms minimal
end Masks

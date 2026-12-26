import Std

/-! Positive control and a guard extension retaining an arbitrary hard core.
The semantic lemmas use the same guard value wherever it occurs. -/
namespace DistanceTransfer

variable {I U V : Type}

abbrev Word (I : Type) := I → Prop
abbrev Test (I : Type) := Word I → Prop

def sub (x y : Word I) := ∀ i, x i → y i
def inc (g : Test I) := ∀ x y, sub x y → g x → g y

def join (x y : Word I) : Word I := fun i => x i ∨ y i
def meet (x y : Word I) : Word I := fun i => x i ∧ y i
def switched (A B G : Test I) (x : Word I) := A x ∨ (B x ∧ ¬ G x)

variable (A B S T : Test I)
variable (u : U → Word I) (v : V → Word I)

def control (x : Word I) :=
  A x ∨ (∃ j, B (meet x (v j))) ∨ (B x ∧ ∀ i, A (join x (u i)))

theorem eliminate
    (terms : ∀ x, S x ↔ ∃ i, sub (u i) x)
    (clauses : ∀ x, ¬ T x ↔ ∃ j, sub x (v j))
    (rise : inc T)
    (total : inc (switched A B (fun x => S x ∧ T x))) (x : Word I) :
    switched A B (fun x => S x ∧ T x) x ↔ control A B u v x := by
  classical
  constructor
  · intro yes
    by_cases passed : A x
    · exact Or.inl passed
    have b := (yes.resolve_left passed).1
    by_cases t : T x
    · refine Or.inr (Or.inr ⟨b,fun i => ?_⟩)
      have up : sub x (join x (u i)) := fun _ h => Or.inl h
      have high : S (join x (u i)) ∧ T (join x (u i)) :=
        ⟨(terms _).mpr ⟨i, fun _ h => Or.inr h⟩, rise _ _ up t⟩
      exact (total _ _ up yes).elim id (fun p => (p.2 high).elim)
    · obtain ⟨j,le⟩ := (clauses _).mp t
      have eq : meet x (v j) = x := by
        funext a
        exact propext ⟨And.left,fun h => ⟨h,le a h⟩⟩
      exact Or.inr (Or.inl ⟨j,eq.symm ▸ b⟩)
  · rintro (a | ⟨j,b⟩ | ⟨b,all⟩)
    · exact Or.inl a
    · have low := (clauses (meet x (v j))).mpr ⟨j,fun _ h => h.2⟩
      exact total (meet x (v j)) x (fun _ h => h.1) (Or.inr ⟨b,fun p => low p.2⟩)
    · by_cases s : S x
      · obtain ⟨i,le⟩ := (terms _).mp s
        have eq : join x (u i) = x := by
          funext a
          exact propext ⟨fun e => e.elim id (le a),Or.inl⟩
        have a := all i
        rw [eq] at a
        exact Or.inl a
      · exact Or.inr ⟨b, fun p => s p.1⟩

/- P is the common positive padding requirement. The selector e exposes
every old input. Padding and e can be functions of the same new wires. -/
def anyBit (x : Word I) := ∃ i, x i
def extended (G : Test I) (x : Word I) (p e : Prop) :=
  (p ∧ switched A B (fun y => G y ∧ p) x) ∨ (e ∧ anyBit x)

theorem absorb (G : Test I) (x : Word I) (p e : Prop) :
    extended A B G x p e ↔ (p ∧ switched A B G x) ∨ (e ∧ anyBit x) := by
  constructor
  · rintro (⟨q,a | ⟨b,h⟩⟩ | w)
    · exact Or.inl ⟨q,Or.inl a⟩
    · exact Or.inl ⟨q,Or.inr ⟨b,fun g => h ⟨g,q⟩⟩⟩
    · exact Or.inr w
  · rintro (⟨q,a | ⟨b,h⟩⟩ | w)
    · exact Or.inl ⟨q,Or.inl a⟩
    · exact Or.inl ⟨q,Or.inr ⟨b,fun g => h g.1⟩⟩
    · exact Or.inr w

theorem restrictCore (G : Test I) (x : Word I) :
    extended A B G x True False ↔ switched A B G x := by
  simp [absorb]

theorem increasing (G : Test I) (total : inc (switched A B G))
    {x y : Word I} {p q e f : Prop} (h : sub x y) (hp : p → q) (he : e → f) :
    extended A B G x p e → extended A B G y q f := by
  rw [absorb,absorb]
  rintro (⟨w,b⟩ | ⟨w,i,a⟩)
  · exact Or.inl ⟨hp w,total _ _ h b⟩
  · exact Or.inr ⟨he w,i,h i a⟩

#print axioms eliminate
#print axioms absorb
#print axioms restrictCore
#print axioms increasing
end DistanceTransfer

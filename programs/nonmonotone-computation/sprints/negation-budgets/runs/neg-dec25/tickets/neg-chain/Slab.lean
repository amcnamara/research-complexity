import Std

/-! The label argument after reducing a total-weight slab to its through
    copies. Each z represents a control word of the chosen weight. need
    and allow encode the constraints imposed by fixed exterior labels. -/
namespace Slab

def phase (w : Nat) : Prop := w % 2 = 0

/-- A fixed answer cannot agree with even parity on both ends of a cover. -/
theorem noControlArrow (w : Nat) (answer : Prop)
    (source : answer ↔ phase w) (target : answer ↔ phase (w+1)) : False := by
  have h := source.symm.trans target
  unfold phase at h
  omega

/-- Controls of smaller weight cannot exit the slab at its last layer.
    Controls of larger weight cannot enter at the first. -/
theorem boundaries {a m x z : Nat} (bound : x ≤ m) :
    (x+z = a → z < a ∨ (z = a ∧ x = 0)) ∧
    (x+z = a+m → a < z ∨ (z = a ∧ x = m)) := by omega

variable {X Z : Type} (edge : X → X → Prop) (lo hi : X)

def Increasing (keep label : X → Prop) : Prop :=
  ∀ x y, edge x y → keep x → keep y → label x → label y

def Core (keep label : X → Prop) : Prop :=
  Increasing edge keep label ∧ (keep lo → label lo) ∧ (keep hi → ¬label hi)

def Across (keep : X → Prop) (need allow : Z → Prop) (L : Z → X → Prop) : Prop :=
  ∀ z, Increasing edge keep (L z) ∧
    (keep lo → need z → L z lo) ∧ (keep hi → L z hi → allow z)

variable {keep : X → Prop} {need allow : Z → Prop} {L : Z → X → Prop}

/-- A single core label works for every choice of exterior constraints. -/
theorem fromCore {label : X → Prop} (good : Core edge lo hi keep label) :
    Across edge lo hi keep need allow (fun _ => label) := by
  exact fun _ => ⟨good.1, fun h _ => good.2.1 h,
    fun h t => False.elim (good.2.2 h t)⟩

/-- Labels for a full parity copy restrict to every retained subgraph. -/
theorem fromParity (good : Across edge lo hi (fun _ => True) need allow L) :
    Across edge lo hi keep need allow L := by
  intro z
  obtain ⟨up, first, last⟩ := good z
  exact ⟨fun x y e _ _ => up x y e trivial trivial,
         fun _ => first trivial, fun _ => last trivial⟩

/-- Either a constant or a single restriction gives the core label, or
    evaluating the old label at lo throughout each copy works for parity.
    This is an existence statement. There is no search algorithm here. -/
theorem extract (good : Across edge lo hi keep need allow L) :
    Core edge lo hi keep (fun _ => False) ∨
    Core edge lo hi keep (fun _ => True) ∨
    (∃ z, Core edge lo hi keep (L z)) ∨
    Across edge lo hi (fun _ => True) need allow (fun z _ => L z lo) := by
  by_cases bottom : keep lo
  · by_cases top : keep hi
    · by_cases drop : ∃ z, L z lo ∧ ¬L z hi
      · obtain ⟨z, one, zero⟩ := drop
        exact .inr (.inr (.inl ⟨z, (good z).1, fun _ => one, fun _ => zero⟩))
      · right; right; right
        intro z
        refine ⟨fun _ _ _ _ _ h => h, fun _ => (good z).2.1 bottom, ?_⟩
        intro _ one
        apply (good z).2.2 top
        exact Classical.byContradiction fun zero => drop ⟨z, one, zero⟩
    · exact .inr (.inl ⟨fun _ _ _ _ _ h => h, fun _ => trivial, fun h _ => top h⟩)
  · exact .inl ⟨fun _ _ _ _ _ h => h, bottom, fun _ h => h⟩

end Slab

#print axioms Slab.noControlArrow
#print axioms Slab.boundaries
#print axioms Slab.fromCore
#print axioms Slab.fromParity
#print axioms Slab.extract

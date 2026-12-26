import Std
namespace Region.Learn

/- Exact equations have coefficient rows, right sides and an evaluation
    function. The closure hypothesis is the linear span implication. -/
variable {X R V : Type}
abbrev Atom (R V : Type) := R → V → Prop
def holds (read : X → R → V) (x : X) (a : Atom R V) : Prop :=
  ∀ r v, a r v → read x r = v
def implied (read : X → R → V) (known : X → Prop) (a : Atom R V) : Prop :=
  ∀ x, known x → holds read x a

theorem freshRow (read : X → R → V) (known : X → Prop) (span : R → Prop)
    (fixed : ∀ r, span r → ∀ x y, known x → known y → read x r = read y r)
    (x : X) (a : Atom R V) (hx : known x) (ok : holds read x a)
    (new : ¬ implied read known a) : ∃ r v, a r v ∧ ¬span r := by
  apply Classical.byContradiction
  intro no
  apply new
  intro y hy r v eq
  have inside : span r := Classical.byContradiction (fun outside => no ⟨r,v,eq,outside⟩)
  exact (fixed r inside y x hy hx).trans (ok r v eq)

variable {J : Type}
theorem keepSelected (a : J → Atom R V) (read : X → R → V)
    (x : X) (covered : J → Prop) (choose : J → R × V)
    (pick : ∀ j, ¬covered j → a j (choose j).1 (choose j).2)
    (yes : ∃ j, holds read x (a j))
    (off : ∀ j, covered j → ¬holds read x (a j)) :
    ∃ j, ¬covered j ∧ read x (choose j).1 = (choose j).2 := by
  obtain ⟨j,h⟩ := yes
  have fresh := fun hj => off j hj h
  exact ⟨j,fresh,h _ _ (pick j fresh)⟩

/-- Agreements on the selected row span plus truth of the sole remaining
    local alternative where needed suffice for the entire clause. -/
theorem oneLocal (a : J → Atom R V) (read : X → R → V)
    (x y : X) (covered : J → Prop)
    (agree : ∀ j, covered j → holds read x (a j) → holds read y (a j))
    (unique : ∀ i j, ¬covered i → ¬covered j → i = j)
    (fallBack : J)
    (localPass : (∀ j, covered j → ¬holds read x (a j)) →
       ¬covered fallBack ∧ holds read y (a fallBack))
    (yes : ∃ j, holds read x (a j)) : ∃ j, holds read y (a j) := by
  by_cases h : ∃ j, covered j ∧ holds read x (a j)
  · obtain ⟨j,hj,ok⟩ := h
    exact ⟨j,agree j hj ok⟩
  · have off := fun j hj ok => h ⟨j,hj,ok⟩
    obtain ⟨j,hj⟩ := yes
    have eq := unique j fallBack (fun c => off j c hj) (localPass off).1
    exact ⟨j,eq.symm ▸ (localPass off).2⟩

#print axioms freshRow
#print axioms keepSelected
#print axioms oneLocal
end Region.Learn

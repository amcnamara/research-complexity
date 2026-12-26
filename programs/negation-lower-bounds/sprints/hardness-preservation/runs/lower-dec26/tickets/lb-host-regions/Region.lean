import Std

namespace Region
variable {I : Type}
abbrev Word (I : Type) := I → Prop
def sub (x y : Word I) := ∀ i, x i → y i

def fill (x b u z : Word I) : Word I :=
  fun i => (x i ∧ ¬ u i) ∨ ((b i ∨ z i) ∧ u i)

/-- A completion inside the enlarged reserve must include all local pivots.
    Minimality and promise correctness are given as separate hypotheses. -/
theorem forced (x b r k u w z : Word I) (h acc : Word I → Prop)
    (small : Word I → Prop)
    (inside : ∀ i, x i → b i ∨ r i ∨ k i)
    (out : ∀ i, k i → ¬ b i)
    (pool : ∀ i, z i → r i ∨ (k i ∧ u i))
    (held : sub w x)
    (minimal : ∀ y, (∀ i, y i → b i ∨ r i ∨ k i) → h y → sub k y)
    (few : ∀ a, (∀ i, a i → x i ∧ u i ∧ ¬ b i) → small a)
    (sound : small (fun i => w i ∧ ¬ fill x b u z i) →
             acc (fill x b u z) → h (fill x b u z))
    (replace : acc (fill x b u z)) :
    sub (fun i => k i ∧ u i) z := by
  have near : small (fun i => w i ∧ ¬ fill x b u z i) := by
    apply few
    intro i a
    have hx := held i a.1
    have hu : u i := Classical.byContradiction fun nu => a.2 (Or.inl ⟨hx,nu⟩)
    exact ⟨hx,hu,fun hb => a.2 (Or.inr ⟨Or.inl hb,hu⟩)⟩
  have mem : ∀ i, fill x b u z i → b i ∨ r i ∨ k i := by
    intro i a
    rcases a with ⟨hx,_⟩ | ⟨hb|hz,_⟩
    · exact inside i hx
    · exact Or.inl hb
    · exact Or.inr ((pool i hz).imp_right And.left)
  intro i ki
  rcases minimal _ mem (sound near replace) i ki.1 with ⟨_,nu⟩ | ⟨hb|hz,_⟩
  · exact False.elim (nu ki.2)
  · exact False.elim (out i ki.1 hb)
  · exact hz

/-- The encoding recovers the old reserve from its enlargement and the
    indices of the selected points in the canonical completion. -/
theorem recover (r t select : Word I) (disj : ∀ i, t i → ¬ r i)
    (kept : sub t select) :
    (fun i => (r i ∨ t i) ∧ ¬(select i ∧ t i)) = r := by
  funext i
  apply propext
  constructor
  · rintro ⟨hr|ht,h⟩
    · exact hr
    · exact False.elim (h ⟨kept i ht,ht⟩)
  · exact fun hr => ⟨Or.inl hr, fun a => disj i a.2 hr⟩

/-- For a mixed clause the chosen side witnesses a rectangle of the term. -/
theorem split {C : Type} (left right : C → Prop) :
    (∀ j, left j ∨ right j) ↔
    ∃ useLeft : C → Prop, (∀ j, useLeft j → left j) ∧
                             (∀ j, ¬ useLeft j → right j) := by
  constructor
  · exact fun yes => ⟨left,fun _ h => h,fun j n => (yes j).resolve_left n⟩
  · rintro ⟨pick,a,b⟩ j
    exact (Classical.em (pick j)).imp (a j) (b j)

#print axioms forced
#print axioms recover
#print axioms split
end Region

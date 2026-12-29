import Std

namespace EssentialJoin

-- t is the tag. p is true for a switch in the predecessor.
-- ok holds at a satisfying witness or for an idle arm.
def ports (t p ok xj yi : Bool) : Prop :=
  let a := t && !p && ok
  let b := t && (!p || !ok)
  yi = !(xj || a) ∧ xj = (yi && b)

theorem condition (t p ok xj yi : Bool) :
    ports t p ok xj yi ↔
    (t = false ∨ ok = true) ∧ xj = false ∧ yi = (!t || p) := by
  unfold ports
  cases t <;> cases p <;> cases ok <;> cases xj <;> cases yi <;> decide

-- x and y record the data (i,j) at the tail and head. A and B may be
-- arbitrary exposed values of the unused successor and predecessor.
abbrev Pair := Bool × Bool

def link (t q c p ok A B : Bool) (x y : Pair) : Prop :=
  ports t p ok x.2 y.1 ∧
    x.1 = (t && (p || (c && B))) ∧
    y.2 = (!t || (q && A))

theorem form (t q c p ok A B : Bool) (x y : Pair) :
    link t q c p ok A B x y ↔
    (t = false ∨ ok = true) ∧ x = (t && (p || (c && B)), false) ∧
      y = (!t || p, !t || (q && A)) := by
  unfold link
  rw [condition]
  simp only [Prod.ext_iff]
  exact ⟨fun ⟨⟨u,v,w⟩,a,b⟩ => ⟨u,⟨a,v⟩,w,b⟩,
         fun ⟨u,⟨a,v⟩,w,b⟩ => ⟨⟨u,v,w⟩,a,b⟩⟩

theorem base (p ok A B : Bool) (x y : Pair) :
    link false false false p ok A B x y ↔
      x = (false,false) ∧ y = (true,true) := by
  simp [form]

theorem connected (p ok A B : Bool) (x y : Pair) :
    (∃ z : Pair, link true false true p ok A B x z ∧
      link true true false p ok A B z y) ↔
    ok = true ∧ x = (p || B,false) ∧ y = (p,A) := by
  simp [form, and_assoc]
  exact fun h _ _ => h

theorem red_unique {p ok A B : Bool} {x z y : Pair}
    (h : link true false true p ok A B x z ∨ link true true false p ok A B z y) :
    z = (p,false) := by
  simp [form] at h
  exact h.elim (fun a => a.2.2) (fun a => a.2.1)

-- With no return carrying t at i, the red words would fail to meet for p=true.
theorem missing_return (A B : Bool) (x y : Pair) :
    ¬ ∃ z : Pair, link true false true true true A B x z ∧
         ports true true true z.2 y.1 ∧ z.1 = false ∧ y.2 = A := by
  rintro ⟨z, h, _, bad, _⟩
  have hz := red_unique (y := y) (Or.inl h)
  simp [hz] at bad

#print axioms condition
#print axioms form
#print axioms base
#print axioms connected
#print axioms red_unique
#print axioms missing_return
end EssentialJoin

import Colour

/- An auxiliary copy allows G to be evaluated ungated, with two inputs per
   coordinate when the fixed point tests have fan-in two. Labels D can hold
   any number of jointly witnessed bits. -/
namespace Printed

abbrev Vertex (D U : Type) := D × Bool × Bool × U × U
variable {D U : Type} (d : D) (o a : U) (G : U → U) (L R : U → D)

def src : Vertex D U := (d, false, false, o, o)

def S (v : Vertex D U) : Vertex D U :=
  (if v.2.1 then R v.2.2.2.1 else L a,
   true, v.2.1, if v.2.1 then v.2.2.2.1 else a, G v.2.2.2.1)

def P (v : Vertex D U) : Vertex D U :=
  (if v.2.2.1 then L v.2.2.2.1 else d,
   v.2.1 && v.2.2.1, false,
   if v.2.2.1 then v.2.2.2.2 else o, if v.2.2.1 then G o else o)

theorem source :
    Selection.Source (S a G L R) (P d o G L) (src d o) := by
  simp [Selection.Source, S, P, src]

theorem answers (ha : G a = a) (b : D) (c t : Bool) (x y : U) :
    Selection.Answer (S a G L R) (P d o G L) (src d o) (b,c,t,x,y) ↔
      c = true ∧ G x = x ∧
      (if t then b = R x ∧ y = G x else b = L x ∧ y = G o ∧ x ≠ a) := by
  cases c <;> cases t <;> simp [Selection.Answer, src, S, P]
  · exact fun bad e f g => bad e.symm f.symm g.symm
  · by_cases e : x = a
    · subst x
      by_cases p : L a = b <;> by_cases h : G o = y <;> simp [ha, p, h]
    · simp [e, Ne.symm e, eq_comm, and_comm, and_assoc, and_left_comm]
  · constructor
    · rintro ⟨h, rfl, e⟩
      exact ⟨e, h.symm, e.symm⟩
    · rintro ⟨e, h, j⟩
      rw [e] at j
      subst y
      exact ⟨h.symm, rfl, e⟩

#print axioms source
#print axioms answers
end Printed

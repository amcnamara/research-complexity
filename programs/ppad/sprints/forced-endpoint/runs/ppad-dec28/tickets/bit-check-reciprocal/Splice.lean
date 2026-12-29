import Mathlib.Tactic.Tauto

/- A direct splice on arbitrary proposals, including one-sided proposals.
   S and P here are the maps on the already enlarged vertex set. -/
namespace Reciprocal
open Classical
noncomputable section

variable {V : Type} (S P F G : V → V) (a b : V → Prop)

def sink (x : V) : Prop := S (P x) = x ∧ P (S x) ≠ x

/-- a and b can exclude names, in particular the distinguished source. -/
def paired (x : V) : Prop :=
  sink S P x ∧ a x ∧ sink P S (F x) ∧ b (F x) ∧ G (F x) = x

/-- Keep a mutual arc. At a free port use a verified partner or self. -/
def splice (x : V) : V :=
  if P (S x) = x then S x else if paired S P F G a b x then F x else x

theorem reciprocal {x : V} (h : paired S P F G a b x) :
    paired P S G F b a (F x) := by
  obtain ⟨l, ha, r, hb, e⟩ := h
  exact ⟨r, hb, by rw [e]; exact l, by rw [e]; exact ha, by rw [e]⟩

/-- Losing the outgoing incidence is equivalent to being an unpaired
    old sink. An isolated word acquires a loop. -/
theorem missing (x : V) :
    splice P S G F b a (splice S P F G a b x) ≠ x ↔
      sink S P x ∧ ¬paired S P F G a b x := by
  by_cases out : P (S x) = x
  · have h := congrArg S out
    simp [splice, sink, out, h]
  by_cases mate : paired S P F G a b x
  · have back := reciprocal S P F G a b mate
    have free := mate.2.2.1.2
    have e := mate.2.2.2.2
    simp [splice, out, mate, free, back, e]
  by_cases inc : S (P x) = x
  · have ns : P x ≠ x := by
      intro he
      rw [he] at inc
      exact out (by rw [inc, he])
    simp [splice, out, mate, inc, ns, sink]
  · have no : ¬paired P S G F b a x := fun h => out h.1.1
    simp [splice, out, mate, inc, no, sink]

def answer (z x : V) : Prop := x ≠ z ∧ (sink S P x ∨ sink P S x)

theorem survivors (z x : V) :
    answer (splice S P F G a b) (splice P S G F b a) z x ↔
      answer S P z x ∧ ¬paired S P F G a b x ∧ ¬paired P S G F b a x := by
  have left := missing S P F G a b x
  have right := missing P S G F b a x
  have sl : paired S P F G a b x → sink S P x := fun h => h.1
  have sr : paired P S G F b a x → sink P S x := fun h => h.1
  unfold answer
  unfold sink at *
  tauto

theorem distinguished (z : V) (p : P z = z) (s : S z ≠ z)
    (live : P (S z) = z) (exclude : ¬ b z) :
    splice P S G F b a z = z ∧ splice S P F G a b z ≠ z ∧
    splice P S G F b a (splice S P F G a b z) = z := by
  have no : ¬paired P S G F b a z := fun h => exclude h.2.1
  have e := congrArg S live
  simp [splice, p, s, live, e, no]

#print axioms reciprocal
#print axioms missing
#print axioms survivors
#print axioms distinguished
end
end Reciprocal

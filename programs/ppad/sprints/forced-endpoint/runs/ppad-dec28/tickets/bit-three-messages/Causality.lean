import Std

/- A local cut value can be recovered given an opposite private input,
   a summary and the preceding incoming values in its cone. We compare
   executions with equal summaries and equal opposite private inputs. -/
namespace Causality

structure Circuit (V : Type) where
  wire : V → V → Prop
  owner : V → Bool
  pin : V → Prop
  rank : V → Nat
  order : ∀ x y, wire x y → rank x < rank y

namespace Circuit
variable {V : Type} (G : Circuit V)

inductive Route : V → V → Prop
  | here (v) : Route v v
  | step {u v z} : G.wire u v → Route v z → Route u z

inductive Free (cut : V → Prop) : V → Prop
  | start {u} : G.pin u → ¬cut u → Free cut u
  | step {u v} : Free cut u → G.wire u v → G.owner u = G.owner v →
      ¬cut v → Free cut v

def Leads (u z : V) := ∃ v, G.wire u v ∧ G.owner u ≠ G.owner v ∧ G.Route v z

theorem extend {u v z} (h : G.Route u v) (t : G.Route v z) : G.Route u z := by
  induction h with
  | here => exact t
  | step e _ ih => exact .step e (ih t)

theorem monotone {u v} (h : G.Route u v) : G.rank u ≤ G.rank v := by
  induction h with
  | here => exact Nat.le_refl _
  | step e _ ih => exact Nat.le_trans (Nat.le_of_lt (G.order _ _ e)) ih

/-- The equality assumptions are only on the receiver's own pins,
    supplied crossing values and summaries. Gate truth tables can vary
    with the vertex and must be the same in the two executions. -/
structure View (sender : Bool) (cut : V → Prop) (x y : V → Bool) : Prop where
  inputs : ∀ v, G.owner v ≠ sender → G.pin v → x v = y v
  gates : ∀ v, ¬G.pin v → (∀ u, G.wire u v → x u = y u) → x v = y v
  summaries : ∀ v, G.owner v = sender → cut v →
    (∀ u, G.owner u ≠ sender → G.Route u v → G.rank u < G.rank v → x u = y u) →
    x v = y v

variable {sender : Bool} {cut : V → Prop} {x y : V → Bool}

/-- If all relevant uncut crossings from the sender are supplied,
    the receiver's target is determined. This includes non-antichains. -/
theorem determines (view : G.View sender cut x y) (z : V) (recv : G.owner z ≠ sender)
    (supplied : ∀ u, G.owner u = sender → G.Free cut u → G.Leads u z → x u = y u) :
    x z = y z := by
  suffices run : ∀ n : Nat, ∀ v, G.rank v < n → G.Route v z →
      (G.owner v ≠ sender ∨ ¬G.Free cut v) → x v = y v from
    run (G.rank z + 1) z (by omega) (.here z) (.inl recv)
  intro n
  induction n with
  | zero => intro v h; omega
  | succ n ih =>
    intro v rank reaches ok
    by_cases stop : G.owner v = sender ∧ cut v
    · apply view.summaries v stop.1 stop.2
      intro u other earlier less
      exact ih u (by omega) (G.extend earlier reaches) (.inl other)
    by_cases pin : G.pin v
    · apply view.inputs v _ pin
      intro own
      exact (ok.resolve_left (fun h => h own)) (.start pin (fun h => stop ⟨own,h⟩))
    apply view.gates v pin
    intro u e
    have small := G.order _ _ e
    by_cases seen : G.owner u ≠ sender ∨ ¬G.Free cut u
    · exact ih u (by omega) (.step e reaches) seen
    have own : G.owner u = sender := by
      apply Classical.byContradiction
      intro h
      exact seen (.inl h)
    have hu : G.Free cut u := by
      apply Classical.byContradiction
      intro h
      exact seen (.inr h)
    apply supplied u own hu
    refine ⟨v,e,?_,reaches⟩
    intro same
    have sv := same.symm.trans own
    exact (ok.resolve_left (fun h => h sv)) (.step hu e same (fun h => stop ⟨sv,h⟩))

/- true is the predecessor side. The auxiliary network crosses from
   predecessor to successor on a Leads arc. -/
def Marked (p : V → Prop) (v : V) :=
  ∃ u, G.owner u = true ∧ G.Free p u ∧ G.Leads u v

theorem first {p : V → Prop} (view : G.View true p x y)
    (v : V) (side : G.owner v ≠ true) (unmarked : ¬G.Marked p v) : x v = y v :=
  G.determines view v side fun u a b c => (unmarked ⟨u,a,b,c⟩).elim

theorem second {p s : V → Prop} (view : G.View false s x y)
    (cutPair : ∀ v, G.owner v = false → (∃ z, G.Leads v z) →
      G.Marked p v → ¬G.Free s v)
    (sent : ∀ v, G.owner v = false → (∃ z, G.Leads v z) → ¬G.Marked p v → x v = y v)
    (z : V) (side : G.owner z ≠ false) : x z = y z := by
  apply G.determines view z side
  intro v own h e
  exact sent v own ⟨z,e⟩ fun mark => cutPair v own ⟨z,e⟩ mark h

#print axioms determines
#print axioms first
#print axioms second
end Circuit
end Causality

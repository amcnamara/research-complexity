import Causality

namespace Causality.Circuit
variable {V : Type} (G : Circuit V) {x y : V → Bool}

def openPort (side : Bool) (cut : V → Prop) (u : V) :=
  G.owner u = side ∧ G.Free cut u ∧ ∃ z, G.Leads u z

/-- No open crossing from S can lead to an open crossing on P.
    Leads allows any number of subsequent returns. -/
def separates (s p : V → Prop) :=
  ∀ u v, G.openPort false s u → G.openPort true p v → ¬G.Leads u v

/-- The second sender can produce just the open P values. -/
theorem feedback {s p : V → Prop} (cut : G.separates s p)
    (first : G.View false s x y) (v : V) (hv : G.openPort true p v) :
    x v = y v := by
  apply G.determines first v (by simp [hv.1])
  intro u own free leads
  exact False.elim (cut u v ⟨own,free,v,leads⟩ hv leads)

/-- After the second message S knows its entire computation. -/
theorem response {p : V → Prop} (second : G.View true p x y)
    (ports : ∀ u, G.openPort true p u → x u = y u)
    (z : V) (hz : G.owner z = false) : x z = y z := by
  apply G.determines second z (by simp [hz])
  intro u own free leads
  exact ports u ⟨own,free,z,leads⟩

/-- Of the open S ports only those leading to the P output need to be sent. -/
theorem output {s : V → Prop} (first : G.View false s x y)
    (z : V) (hz : G.owner z = true)
    (last : ∀ u, G.openPort false s u → G.Leads u z → x u = y u) : x z = y z := by
  apply G.determines first z (by simp [hz])
  intro u own free leads
  exact last u ⟨own,free,z,leads⟩ leads

#print axioms feedback
#print axioms response
#print axioms output
end Causality.Circuit

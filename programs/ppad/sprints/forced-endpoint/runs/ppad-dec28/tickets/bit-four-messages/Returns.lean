import Cut

/- No open S crossing leads to an open P crossing leading to another
   open S crossing. The first and third sets may use different cuts. -/
namespace Causality.Circuit
variable {V : Type} (G : Circuit V) {x y : V → Bool}

def early (s p : V → Prop) (v : V) :=
  G.openPort true p v ∧ ∀ u, G.openPort false s u → ¬ G.Leads u v

def blocks (s p t : V → Prop) :=
  ∀ u v w, G.openPort false s u → G.openPort true p v → G.openPort false t w →
    G.Leads u v → ¬ G.Leads v w

variable {s p t : V → Prop}

theorem earlyKnown (first : G.View false s x y)
    (v : V) (e : G.early s p v) : x v = y v := by
  apply G.determines first v (by simp [e.1.1])
  intro u own free leads
  exact False.elim (e.2 u ⟨own, free, v, leads⟩ leads)

theorem thirdKnown (cut : G.blocks s p t)
    (second : G.View true p x y)
    (known : ∀ v, G.early s p v → x v = y v)
    (w : V) (port : G.openPort false t w) : x w = y w := by
  apply G.determines second w (by simp [port.1])
  intro v own free leads
  have h : G.openPort true p v := ⟨own,free,w,leads⟩
  exact known v ⟨h,fun u op lead => cut u v w op h port lead leads⟩

theorem fourthKnown (view : G.View false t x y)
    (sent : ∀ w, G.openPort false t w → x w = y w)
    (v : V) (pSide : G.owner v = true) : x v = y v :=
  G.output view v pSide (fun w op _ => sent w op)

theorem answerKnown (second : G.View true p x y)
    (before : ∀ v, G.early s p v → x v = y v)
    (last : ∀ v, G.openPort true p v → ¬ G.early s p v → x v = y v)
    (z : V) (sSide : G.owner z = false) : x z = y z := by
  apply G.response second _ z sSide
  intro v port
  by_cases e : G.early s p v
  · exact before v e
  · exact last v port e

#print axioms earlyKnown
#print axioms thirdKnown
#print axioms fourthKnown
#print axioms answerKnown
end Causality.Circuit

import Std

/-! Two local distance implications and the budget of sensitive marks. -/
namespace Saturation
variable {V : Type}

/-- Only the displayed finite-distance facts are needed. Work in a component. -/
structure MetricGraph (V : Type) where
  E : V → V → Prop
  d : V → V → Nat
  symm : ∀ a b, d a b = d b a
  refl : ∀ a, d a a = 0
  same : ∀ a b, d a b = 0 → a = b
  step : ∀ a b c, E a b → d a c ≤ d b c + 1
  step' : ∀ a b c, E a b → d b c ≤ d a c + 1
  first : ∀ a b, 0 < d a b → ∃ c, E a c ∧ d a b = d c b + 1

namespace MetricGraph
variable (G : MetricGraph V)

def witness (r y : V) (k : Nat) : Prop :=
  G.d r y = k ∧ ∀ z, G.E y z → G.d r z + 1 = k

/-- If the projected penultimate points are all at distance three and exhaust
    the old ports, the projected endpoint is a genuine old witness. -/
theorem exhaust (r y : V) (alive : ∃ z, G.E y z)
    (layers : ∀ z, G.E y z → G.d r z = 3) : G.witness r y 4 := by
  obtain ⟨z, hz⟩ := alive
  have pos : 0 < G.d y r := by
    have := G.step' y z r hz
    have hzr : G.d z r = 3 := (G.symm z r).trans (layers z hz)
    omega
  obtain ⟨u, hu, heq⟩ := G.first y r pos
  refine ⟨?_, fun v hv => by rw [layers v hv]⟩
  rw [G.symm r y, heq, G.symm u r, layers u hu]

/-- Missing one of the two branches would give a forbidden witness at three.
    The statement uses actual distances, including the overlapping-path case. -/
theorem reverse (r y : V) (sat : G.witness r y 4)
    (none : ∀ x, ¬ G.witness x y 3)
    (two : ∀ a, G.E r a → ∃ b, G.E r b ∧ ∀ c, G.E r c → c = a ∨ c = b) :
    G.witness y r 4 := by
  obtain ⟨dist, layers⟩ := sat
  refine ⟨(G.symm y r).trans dist, ?_⟩
  intro a ha
  rw [G.symm y a]
  obtain ⟨b, hb, pair⟩ := two a ha
  by_cases good : G.d a y + 1 = 4
  · exact good
  exfalso
  apply none b
  constructor
  · obtain ⟨c, hc, hc'⟩ := G.first r y (by omega)
    rcases pair c hc with h | h
    · subst c
      omega
    · subst c
      omega
  · intro z hz
    have hrz := layers z hz
    obtain ⟨c, hc, hc'⟩ := G.first r z (by omega)
    rcases pair c hc with h | h
    · subst c
      have h1 := G.step r a y ha
      have h2 := G.step y z a hz
      rw [G.symm y a, G.symm z a] at h2
      omega
    · subst c
      omega

end MetricGraph

/-- The isolate contribution allows one extra sensitive mark, even if the
    common-multiple construction itself has already lost that vote. -/
theorem budget (x y : Nat) (d : Int) (isolates : d ≤ 2)
    (nonneg : 0 ≤ d + 2 * (x : Int) - 2 * (y : Int)) :
    y ≤ x + 1 ∧ x + y ≤ 2 * x + 1 := by
  omega

#print axioms MetricGraph.exhaust
#print axioms MetricGraph.reverse
#print axioms budget
end Saturation

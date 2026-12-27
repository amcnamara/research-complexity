import Std

namespace OracleSelector

variable {V I : Type}

/-- A path avoiding designated vertices, with the final vertex exempt. -/
inductive Reach (edge : V → V → Prop) (designated : V → Prop) (a : V) : V → Prop
  | start : Reach edge designated a a
  | extend {u v} : Reach edge designated a u → ¬ designated u →
      edge u v → Reach edge designated a v

/-- A stopped cone containing the endpoint of such a path strictly inside it
    also contains the raw starting vertex. Thus it must own that raw input.
    The endpoint can itself be another block's designated selector. -/
theorem owns_path (edge : V → V → Prop) (designated : V → Prop)
    (stop inside data : I → V → Prop)
    (allStops : ∀ j v, stop j v → designated v)
    (back : ∀ j u v, inside j v → ¬ stop j v → edge u v → inside j u)
    (only : ∀ i j a, data i a → inside j a → ¬ stop j a → i = j)
    {i j : I} {a v : V} (raw : data i a) (path : Reach edge designated a v)
    (member : inside j v) (openEnd : ¬ stop j v) : i = j := by
  induction path with
  | start => exact only i j a raw member openEnd
  | @extend u w _ clear e ih =>
    exact ih (back j u w member openEnd e) (fun h => clear (allStops j u h))

/-- The fixed-sign property on a single private input suffices.
    The two functions f and g compute the two observations of the wire. -/
theorem can_equalize (f g : Bool → Bool)
    (sameSign : (f false ≤ f true ∧ g false ≤ g true) ∨
                (f true ≤ f false ∧ g true ≤ g false))
    (inject : (f false, g false) ≠ (f true, g true)) :
    ∃ x, f x = g x := by
  generalize ha : f false = a at *
  generalize hb : g false = b at *
  generalize hc : f true = c at *
  generalize hd : g true = d at *
  have h : a = b ∨ c = d := by
    revert sameSign inject
    cases a <;> cases b <;> cases c <;> cases d <;> decide
  rcases h with h | h
  · exact ⟨false, ha.trans (h.trans hb.symm)⟩
  · exact ⟨true, hc.trans (h.trans hd.symm)⟩

/-- A balanced observation of two private bits at their first meeting
    has exactly one nonconstant child. Each child is specified by its
    values on false and true, as is the unary computation after meeting. -/
theorem meeting (conjunction x₀ x₁ y₀ y₁ h₀ h₁ : Bool)
    (balanced :
      let lane := fun x y : Bool =>
        if (if conjunction then x && y else x || y) then h₁ else h₀
      (lane x₀ y₀).toNat + (lane x₀ y₁).toNat +
        (lane x₁ y₀).toNat + (lane x₁ y₁).toNat = 2) :
    (x₀ ≠ x₁ ∧ y₀ = y₁) ∨ (x₀ = x₁ ∧ y₀ ≠ y₁) := by
  revert balanced
  cases conjunction <;> cases x₀ <;> cases x₁ <;> cases y₀ <;>
    cases y₁ <;> cases h₀ <;> cases h₁ <;> decide

/-- Weighted local bounds in two copies imply an ordinary edge bound
    after gluing the one-private endpoints. -/
theorem glued (e₀ e₁ u₀ u₁ r₀ r₁ u : Nat)
    (h₀ : 2 * e₀ ≤ u₀ + 2 * r₀) (h₁ : 2 * e₁ ≤ u₁ + 2 * r₁)
    (left : u₀ ≤ u) (right : u₁ ≤ u) : e₀ + e₁ ≤ u + r₀ + r₁ := by
  omega

/-- The integer accounting behind the full binary estimate, with an
    arbitrary integer upper bound on the graph excess. -/
theorem binary_count (B S D a u v r E d excess : Nat)
    (bits : B = a + u + 2 * v) (terms : a ≤ 2 * D)
    (edges : B + S + u + v + r + E + d ≤ 2 * S + D)
    (graph : 2 * v ≤ u + 2 * (r + D) + 1 + excess + 2 * E) :
    7 * B ≤ 4 * S + 12 * D + 1 + excess := by
  omega

end OracleSelector

#print axioms OracleSelector.owns_path
#print axioms OracleSelector.can_equalize
#print axioms OracleSelector.meeting
#print axioms OracleSelector.glued
#print axioms OracleSelector.binary_count

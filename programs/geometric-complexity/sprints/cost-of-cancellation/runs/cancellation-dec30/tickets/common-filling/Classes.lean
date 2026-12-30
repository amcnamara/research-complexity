/- The two-state projection test. The argument uses only equality of
   endpoint labels and the absence of three distinct local states.
   Geometry and central symmetry are hypotheses in the accompanying note. -/
namespace FillingClasses

variable {V L : Type} (bit : L → V → Bool) (adj : V → V → Prop)

def varies (i : V) : Prop :=
  ∃ x y, bit x i ≠ bit y i

def state (i j : V) (x : L) : Bool × Bool := (bit x i, bit x j)

def twoStates : Prop :=
  ∀ i j, adj i j → ∀ x y z, state bit i j x = state bit i j y ∨
    state bit i j x = state bit i j z ∨ state bit i j y = state bit i j z

theorem determined (h : twoStates bit adj) {i j : V} (edge : adj i j)
    (v : varies bit i) (x y : L) (e : bit x i = bit y i) : bit x j = bit y j := by
  obtain ⟨u, w, diff⟩ := v
  have step : ∀ z, bit x i ≠ bit z i → bit x j = bit y j := by
    intro z nz
    rcases h i j edge x y z with a | b | c
    · exact congrArg Prod.snd a
    · exact (nz (congrArg Prod.fst b)).elim
    · exact (nz (e.trans (congrArg Prod.fst c))).elim
  by_cases g : bit x i = bit u i
  · exact step w (fun e' => diff (g.symm.trans e'))
  · exact step u g

/-- A dominating choice among varying coordinates suffices. In particular
    take any maximal independent subset of those coordinates. -/
theorem separates (h : twoStates bit adj) (keep : V → Prop)
    (dom : ∀ j, varies bit j → keep j ∨ ∃ i, keep i ∧ varies bit i ∧ adj i j)
    (x y : L) (eq : ∀ i, keep i → bit x i = bit y i) : bit x = bit y := by
  funext j
  by_cases d : bit x j = bit y j
  · exact d
  · rcases dom j ⟨x, y, d⟩ with k | ⟨i, ki, v, edge⟩
    · exact eq j k
    · exact determined bit adj h edge v x y (eq i ki)

/-- On a free pair of components, positive total interaction weight
    forbids spread strictly less than that weight. -/
theorem square (c00 c01 c10 c11 w : Int)
    (diff : c01 + c10 - c00 - c11 = 2*w)
    (a : c01 - c00 < w) (b : c10 - c11 < w) : False := by omega

/-- One weighted XOR contributes two units of mixed difference exactly
    when its two ends are on different free components. -/
def cut (x y : Bool) : Int := if x = y then 0 else 1

theorem crossing (x y u v : Bool) :
    cut x y + cut u v - cut (x && u) (y && v) - cut (x || u) (y || v) =
    if x ≠ y ∧ u ≠ v ∧ x ≠ u then 2 else 0 := by
  cases x <;> cases y <;> cases u <;> cases v <;> decide

#print axioms determined
#print axioms separates
#print axioms square
#print axioms crossing
end FillingClasses

namespace FillingClasses

/-- Integral special case after doubling the midpoint inequality.
    The true gap is at least five, while errors contribute at most four. -/
theorem midpoint (l m r dl dm dr : Int)
    (gap : 5 ≤ l+r-2*m)
    (hl : -1 ≤ dl) (hm : dm ≤ 1) (hr : -1 ≤ dr) :
    2*(m+dm) < (l+dl)+(r+dr) := by omega

/-- An integer spread dominates any forest crossing count when each
    selected contact has weight at least one. -/
theorem forest (lo hi c d u v mass edges : Int)
    (h1 : c ≤ hi) (h2 : d ≤ hi) (h3 : lo ≤ u) (h4 : lo ≤ v)
    (cross : c+d-u-v = 2*mass) (he : edges ≤ mass) :
    edges ≤ hi-lo := by omega

#print axioms midpoint
#print axioms forest
end FillingClasses

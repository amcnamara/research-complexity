import Mathlib.Data.Bool.Basic

namespace Simultaneous

/- Which enabled literals must pass? The two late witnesses can be
   chosen freely for these tests. Their signs are already absorbed. -/
def prog (useOr a b c l k : Bool) : Bool :=
  c && (l || if useOr then b || (k && a) else b && (k || a))

theorem expose (useOr a b : Bool) :
    (∀ c, prog useOr a b c true false = c) ∧
    (∀ v, prog useOr a v true false (!useOr) = v) ∧
    prog useOr a (!useOr) true false useOr = a ∧
    (∀ c, prog useOr a b c false useOr =
      (c && if useOr then b || a else b && a)) := by
  cases useOr <;> cases a <;> cases b <;> decide

theorem exposePair (a : Bool) :
    (∀ b : Bool, (b && (true || a)) = b) ∧
    (∀ b : Bool, (b && (false || a)) = (b && a)) := by
  cases a <;> decide

/-- At a direct input of a meeting, the physical literal for zero
    has one fixed value. Its row cannot be both constant and essential
    when the other input and the output can be independently signed. -/
theorem noDirect (row l₀ r₀ l₁ r₁ : Bool → Bool)
    (onto : Function.Surjective l₀) (inj : Function.Injective r₀)
    (blocked : ∀ b, r₀ (row (l₀ b)) = false)
    (enabled : ∀ b, r₁ (row (l₁ b)) = b) : False := by
  have same (u v : Bool) : row u = row v := by
    obtain ⟨a, rfl⟩ := onto u
    obtain ⟨b, rfl⟩ := onto v
    exact inj ((blocked a).trans (blocked b).symm)
  have e := congrArg r₁ (same (l₁ false) (l₁ true))
  simp only [enabled] at e
  contradiction

abbrev Triple := Bool × Bool × Bool

def prod3 (x : Triple) := x.2.2 && (x.2.1 && x.1)
def mixed (x : Triple) := x.2.2 && (x.2.1 || x.1)

theorem repeated (z : Bool) : ∃ x y, x ≠ y ∧ mixed x = z ∧ mixed y = z := by
  cases z
  · exact ⟨(false,false,false), (false,true,false), by decide⟩
  · exact ⟨(true,false,true), (false,true,true), by decide⟩

theorem unique (x : Triple) (h : prod3 x = true) :
    x = (true, true, true) := by
  rcases x with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;> first | rfl | contradiction

/-- Any fixed ternary composite fails, even with arbitrary bijective
    recoding of its entire input on either setting. -/
theorem noAdjacent (f : Triple → Bool) (p q : Triple → Triple)
    (s t : Bool → Bool) (onto : Function.Surjective p)
    (inj : Function.Injective q) (outInj : Function.Injective t)
    (one : ∀ x, s (f (p x)) = prod3 x)
    (three : ∀ x, t (f (q x)) = mixed x) : False := by
  let u : Triple := (true,true,true)
  have rare (v : Triple) (h : f v = f (p u)) : v = p u := by
    obtain ⟨w,rfl⟩ := onto v
    have hw : prod3 w = true := (one w).symm.trans
      ((congrArg s h).trans (one u))
    exact congrArg p (unique w hw)
  obtain ⟨a,b,ne,ea,eb⟩ := repeated (t (f (p u)))
  have ha := rare (q a) (outInj ((three a).trans ea))
  have hb := rare (q b) (outInj ((three b).trans eb))
  exact ne (inj (ha.trans hb.symm))

/-- When the late witness is killed to one the output must be c alone,
even though the earlier data input has already been enabled.
An essential fixed meeting cannot ignore a nonconstant first port. -/
theorem mustBlock (gate : Bool → Bool → Bool) (a b post : Bool → Bool)
    (ontoA : Function.Surjective a) (ontoB : Function.Surjective b)
    (outInj : Function.Injective post)
    (essential : ∃ i j k, gate i k ≠ gate j k)
    (project : ∀ u v, post (gate (a u) (b v)) = v) : False := by
  obtain ⟨i,j,k,h⟩ := essential
  obtain ⟨u,rfl⟩ := ontoA i
  obtain ⟨v,rfl⟩ := ontoA j
  obtain ⟨w,rfl⟩ := ontoB k
  exact h (outInj ((project u w).trans (project v w).symm))

/-- For an AND-type table, both possible nonconstant sections in
    the first coordinate have to agree. A signed XOR always transmits. -/
theorem sameLiteral (i j out : Bool → Bool) (v w : Bool)
    (first : (i false && j v) ≠ (i true && j v))
    (second : (i false && j w) ≠ (i true && j w)) :
    ∀ x, out (i x && j v) = out (i x && j w) := by
  intro x
  have hv : j v = true := by cases h : j v <;> simp_all
  have hw : j w = true := by cases h : j w <;> simp_all
  rw [hv, hw]

theorem signedXor (a b : Bool) :
    xor (xor false a) b ≠ xor (xor true a) b := by
  cases a <;> cases b <;> decide

#print axioms mustBlock
#print axioms sameLiteral
#print axioms signedXor
#print axioms expose
#print axioms exposePair
#print axioms noDirect
#print axioms noAdjacent
end Simultaneous

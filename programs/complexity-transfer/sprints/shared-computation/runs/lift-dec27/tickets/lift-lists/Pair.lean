import Std

/- Two table cells per variable. For an edge with forced pattern (u,v),
   pol = true puts that pattern on the positive sign. The duplicate swaps signs.
   The two row bits are identical. -/
namespace ListPair

def pat (pol s u : Bool) : Bool := if pol = s then u else !u

def col (pol u v : Bool) (b c : Bool → Bool) : Bool :=
  if b false = b true then (if b false = u then pol else !pol)
  else if c false = c true then (if c false = v then pol else !pol)
  else (u ^^ b false) ^^ (v ^^ c false)

private theorem constantCase (pol s u w : Bool) (h : w = pat pol s u) :
    (if w = u then pol else !pol) = s := by
  rw [h]
  cases pol <;> cases s <;> cases u <;> rfl

private theorem mixedCase (a : Bool) (b : Bool → Bool) (h : b false ≠ b true) :
    (b a ^^ b false) = a := by
  cases a <;> cases h1 : b false <;> cases h2 : b true <;> simp [h1,h2] at h ⊢

private theorem shift (pol s u v b c : Bool) :
    ((u ^^ b) ^^ (v ^^ c)) = ((pat pol s u ^^ b) ^^ (pat pol s v ^^ c)) := by
  unfold pat
  split
  · rfl
  · cases u <;> cases v <;> cases b <;> cases c <;> rfl

theorem localSound (pol u v a d : Bool) (b c : Bool → Bool)
    (hx : b a = pat pol (a ^^ d) u) (hy : c d = pat pol (a ^^ d) v) :
    col pol u v b c = (a ^^ d) := by
  unfold col
  split
  · next hb =>
    exact constantCase _ _ _ _ ((show b false = b a by cases a <;> simp [hb]).trans hx)
  · next hb =>
    split
    · next hc =>
      exact constantCase _ _ _ _ ((show c false = c d by cases d <;> simp [hc]).trans hy)
    · next hc =>
      rw [shift pol (a ^^ d), ← hx, ← hy, mixedCase a b hb, mixedCase d c hc]

theorem duplicate (u v : Bool) (b c : Bool → Bool)
    (h : b false = b true ∨ c false = c true) :
    col true u v b c ≠ col false u v b c := by
  unfold col
  by_cases hb : b false = b true
  · by_cases hu : b false = u <;> simp [hb,hu]
  · have hc := h.resolve_left hb
    by_cases hv : c false = v <;> simp [hb,hc,hv]

theorem mixed (pol u v : Bool) (b c : Bool → Bool)
    (hb : b false ≠ b true) (hc : c false ≠ c true) :
    col pol u v b c = ((u ^^ b false) ^^ (v ^^ c false)) := by
  simp [col,hb,hc]

#print axioms localSound
#print axioms duplicate
#print axioms mixed
end ListPair

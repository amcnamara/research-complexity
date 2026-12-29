import Std

/- Work pointwise. A correction bit is present iff it has a witness.
The forced sides are then the two colours with no opposite reply
and neither correction. There is no constraint on a reply in a
corrected instance except that the final output must agree. -/
namespace Joint

def reply (r₀ r₁ z : Bool) : Bool := if z then r₁ else r₀

def valid (r₀ r₁ c₀ c₁ v : Bool) : Bool :=
  (r₀ || r₁) && (!c₀ || !v) && (!c₁ || v) &&
  ((c₀ || c₁) || ((!r₀ || !v) && (!r₁ || v)))

def change (z c₀ c₁ : Bool) : Bool := z ^^ (if z then c₀ else c₁)

/-- The baseline graph and the certified default can be independent.
Attach one opposite-colour edge per witness of either correction. -/
def combine (r₀ r₁ c₀ c₁ d hit v : Bool) : Bool :=
  let a₀ := c₀ || (hit && d)
  let a₁ := c₁ || (hit && !d)
  let u₀ := r₀ || a₀ || a₁
  let u₁ := r₁ || a₀ || a₁
  !(valid r₀ r₁ c₀ c₁ v && ((d ^^ hit) == v)) ||
  (valid u₀ u₁ a₀ a₁ v && reply u₀ u₁ d &&
   ((u₀ && u₁) == (a₀ || a₁)) &&
   (!u₀ || (change false a₀ a₁ == v)) &&
   (!u₁ || (change true a₀ a₁ == v)) &&
   ((if d then a₀ else a₁) == hit))

theorem simultaneous : ∀ r₀ r₁ c₀ c₁ d hit v : Bool,
    combine r₀ r₁ c₀ c₁ d hit v = true := by decide

/-- For any decoder, an attainable selected reply gives the default
on no and a positive test for when it changes. -/
theorem chosen (d q n y v : Bool)
    (no yes : Bool → Bool) (test : Bool → Bool)
    (attainable : Bool → Prop)
    (can : attainable d)
    (good : ∀ z, attainable z → (if test z then yes z else no z) = v)
    (hn : no d = n) (hy : yes d = y) (hq : test d = q) :
    (n ^^ (q && (y != n))) = v := by
  have h := good d can
  rw [hn,hy,hq] at h
  cases q <;> cases n <;> cases y <;> simpa using h

#print axioms simultaneous
#print axioms chosen
end Joint

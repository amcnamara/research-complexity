import Std

/- Columns d and e are no and yes. Syntactic case tests depend on
neither the question answer nor the set of reachable graph bits. -/
namespace OrderCheck

def base (d₀ d₁ e₀ e₁ z : Bool) : Bool :=
  if d₀ == d₁ then d₀ else if e₀ == e₁ then !e₀ else if z then d₁ else d₀

def event (d₀ d₁ e₀ e₁ r₀ r₁ q : Bool) : Bool :=
  if d₀ == d₁ then q && ((r₀ && (e₀ != d₀)) || (r₁ && (e₁ != d₁)))
  else if e₀ == e₁ then q || (r₀ && (d₀ == e₀)) || (r₁ && (d₁ == e₀))
  else q && ((r₀ && (e₀ != d₀)) || (r₁ && (e₁ != d₁)))

def valid (d₀ d₁ e₀ e₁ r₀ r₁ q v : Bool) : Bool :=
  (r₀ || r₁) && (!r₀ || ((if q then e₀ else d₀) == v)) &&
                  (!r₁ || ((if q then e₁ else d₁) == v))

def check (d₀ d₁ e₀ e₁ r₀ r₁ q v : Bool) : Bool :=
  let b₀ := base d₀ d₁ e₀ e₁ false
  let b₁ := base d₀ d₁ e₀ e₁ true
  let hit := event d₀ d₁ e₀ e₁ r₀ r₁ q
  !valid d₀ d₁ e₀ e₁ r₀ r₁ q v ||
    ((!r₀ || !r₁ || (b₀ == b₁)) &&
     (!r₀ || ((b₀ ^^ hit) == v)) && (!r₁ || ((b₁ ^^ hit) == v)))

theorem columns : ∀ d₀ d₁ e₀ e₁ r₀ r₁ q v : Bool,
    check d₀ d₁ e₀ e₁ r₀ r₁ q v = true := by decide

/-- After fixing an accepting path and one endpoint, the same default
and positive event cannot serve for a changed correct answer. -/
theorem flip (v d : Bool) (hit : Prop) (initial : v ≠ d)
    (keep : v ≠ d → hit) (second : hit ↔ (!v) ≠ d) : False := by
  have h := second.mp (keep initial)
  cases v <;> cases d <;> simp_all

#print axioms columns
#print axioms flip
end OrderCheck

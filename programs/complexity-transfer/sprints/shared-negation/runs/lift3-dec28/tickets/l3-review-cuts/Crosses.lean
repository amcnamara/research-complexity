import Mathlib.Tactic

/- The four words are two diagonal inputs and both orientations of one
   common crossing. Renumber the two sides separately in each circuit. -/
namespace PhysicalCuts

def pick (i s : Bool) := if s then !i else i

/-- A crossing wire either agrees on the two original inputs or agrees
    on both crossed inputs. In the second case, carry both executions
    through the induction before using the wire. -/
structure Square (V : Type) where
  side : V → Bool
  rank : V → ℕ
  edge : V → V → Prop
  earlier : ∀ u v, edge u v → rank u < rank v
  diag : Bool → V → Bool
  mixed : Bool → V → Bool
  step : ∀ v i, (∀ u, edge u v → mixed i u = diag (pick i (side v)) u) →
    mixed i v = diag (pick i (side v)) v
  wire : ∀ u v, edge u v → side u ≠ side v →
    diag false u = diag true u ∨ mixed false u = mixed true u

theorem cross {V : Type} (q : Square V) (v : V) (i : Bool) :
    q.mixed i v = q.diag (pick i (q.side v)) v := by
  suffices aux : ∀ n u, q.rank u < n → ∀ j,
      q.mixed j u = q.diag (pick j (q.side u)) u from
    aux _ v (Nat.lt_succ_self _) i
  intro n
  induction n with
  | zero => intro u h; omega
  | succ n ih =>
    intro w hw j
    apply q.step w j
    intro u he
    have lt := q.earlier u w he
    have localEq := ih u (by omega)
    by_cases same : q.side u = q.side w
    · rw [localEq j, same]
    have eq : q.diag false u = q.diag true u := by
      rcases q.wire u w he same with h | h
      · exact h
      rw [localEq false, localEq true] at h
      cases hs : q.side u <;> simp [hs, pick] at h
      · exact h
      · exact h.symm
    rw [localEq j]
    cases pick j (q.side u) <;> cases pick j (q.side w) <;> simp [eq]

theorem incompatible {U V : Type} (a : Square U) (b : Square V) (u : U) (v : V)
    (yes : ∀ i, a.diag i u = true) (no : ∀ i, b.diag i v = false)
    (agree : a.mixed false u = b.mixed false v) : False := by
  rw [cross a, cross b, yes, no] at agree
  contradiction

#print axioms cross
#print axioms incompatible
end PhysicalCuts

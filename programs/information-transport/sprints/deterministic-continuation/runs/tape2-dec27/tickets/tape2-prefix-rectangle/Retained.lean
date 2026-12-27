import Std

/- Project a unit walk to the two sides of a fixed edge. True is the
side containing the exterior site. A true → false transition is
one departure from that very site. Repeated sides allow stays. -/
namespace GuardedReturns

def crosses : Bool → List Bool → Nat
  | _, [] => 0
  | s, t :: ts => (if s = t then 0 else 1) + crosses t ts

def away : Bool → List Bool → Nat
  | _, [] => 0
  | s, t :: ts => (if s && !t then 1 else 0) + away t ts

theorem balance (s : Bool) (path : List Bool) :
    crosses s path + s.toNat ≤ 2 * away s path + 1 := by
  induction path generalizing s with
  | nil => cases s <;> decide
  | cons t ts ih =>
    specialize ih t
    cases s <;> cases t <;>
      simp [crosses, away] at * <;> omega

structure Column where
  side : Bool
  later : List Bool
  departures : Nat
  covers : away side later ≤ departures

def traffic (cols : List Column) := (cols.map fun c => crosses c.side c.later).sum

def charge (B : Nat) (cols : List Column) :=
  (cols.map fun c => min B c.departures).sum

theorem clipped (B : Nat) (cols : List Column) :
    B ≤ charge B cols ∨ traffic cols ≤ 2 * charge B cols + cols.length := by
  induction cols with
  | nil => simp [traffic, charge]
  | cons col more ih =>
    have h : crosses col.side col.later ≤ 2 * col.departures + 1 := by
      have := balance col.side col.later
      have := col.covers
      omega
    simp only [traffic, charge, List.map_cons, List.sum_cons, List.length_cons] at *
    omega

/-- For L = floor(gamma B / 3), aggregate traffic at least 3L and
at most L columns imply charge L even after per-column clipping. -/
theorem aggregate (B L : Nat) (cols : List Column) (cap : L ≤ B)
    (short : cols.length ≤ L) (heavy : 3 * L ≤ traffic cols) :
    L ≤ charge B cols := by
  have := clipped B cols
  omega

/-- Use this at every internal site before counting each incident
edge at its at most two endpoints. -/
theorem atSite (B departures left right : Nat) (h : departures ≤ left + right) :
    min B departures ≤ min B left + min B right := by omega

#print axioms balance
#print axioms clipped
#print axioms aggregate
#print axioms atSite

end GuardedReturns

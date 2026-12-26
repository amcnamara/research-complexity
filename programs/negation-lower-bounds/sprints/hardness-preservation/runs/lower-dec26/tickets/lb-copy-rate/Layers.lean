import Std

/- Equation (5). Classify each vertex of a residual block into the prefix,
the rest of the Hall side, or the outside of that side. Lists retain
multiplicities. The source shore can be either shore. -/
namespace HallLayer

inductive Zone where
  | front | back | out
  deriving DecidableEq

open Zone
abbrev Arc := Zone × Zone

def bit (z a : Zone) : Int := if z = a then 1 else 0

def value (a b : Zone) (e : Arc) : Int := bit e.1 a * bit e.2 b

def series (g : Arc → Int) : List Arc → Int
  | [] => 0
  | e :: t => g e + series g t

def excess (a : Zone) (M : List Arc) : Int :=
  series (fun e => bit e.1 a - bit e.2 a) M

def edges (a b : Zone) (M : List Arc) : Int := series (value a b) M

def flow (M : List Arc) := edges front back M - edges back front M
def sizeCut (M : List Arc) := edges front back M + edges back front M

theorem nonnegative (a b : Zone) (M : List Arc) : 0 ≤ edges a b M := by
  induction M with
  | nil => exact Int.le_refl 0
  | cons e t ih =>
    apply Int.add_nonneg _ ih
    exact Int.mul_nonneg (by unfold bit; split <;> decide) (by unfold bit; split <;> decide)

theorem count (M : List Arc) :
    excess front M = flow M + edges front out M - edges out front M ∧
    excess back M = -flow M + edges back out M - edges out back M := by
  induction M with
  | nil => decide
  | cons e t ih =>
    obtain ⟨a, b⟩ := e
    cases a <;> cases b <;>
      simp [excess, flow, edges, series, value, bit] at * <;> omega

theorem balance (X Y : List Arc) (E : Int)
    (sameFront : excess front X = excess front Y)
    (sameBack : excess back X = excess back Y)
    (xLeavesFront : edges back out X = 0)
    (yLeavesBack : edges front out Y = 0)
    (cx : sizeCut X ≤ E) (cy : sizeCut Y ≤ E) :
    flow Y - flow X =
      excess front X + excess back X + edges out front Y + edges out back X ∧
    flow Y - flow X ≤ 2 * E := by
  have hx := count X
  have hy := count Y
  have h1 := nonnegative front back X
  have h2 := nonnegative back front Y
  unfold flow sizeCut at *
  omega

theorem entrance (X Y : List Arc) (E : Int)
    (sameFront : excess front X = excess front Y)
    (sameBack : excess back X = excess back Y)
    (xLeavesFront : edges back out X = 0)
    (yLeavesBack : edges front out Y = 0)
    (cx : sizeCut X ≤ E) (cy : sizeCut Y ≤ E)
    (positive : 0 < excess front X + excess back X) :
    0 < E ∧ edges out front Y < 2 * E ∧ edges out back X < 2 * E := by
  have h := balance X Y E sameFront sameBack xLeavesFront yLeavesBack cx cy
  have nf := nonnegative out front Y
  have nb := nonnegative out back X
  omega

#print axioms nonnegative
#print axioms count
#print axioms balance
#print axioms entrance
end HallLayer

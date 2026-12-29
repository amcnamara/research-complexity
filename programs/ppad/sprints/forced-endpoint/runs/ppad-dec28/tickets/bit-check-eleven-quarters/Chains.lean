import Std

/- Two uses of chains. Wiring (including the independence of the side
   inputs from the eliminated variable) is checked separately by hand. -/
namespace ChainCheck

/-- Fold the signs of wires and XOR-type tables into their side inputs.
    The input to the first gate is x, and the head of the list is the
    signed side input to that gate. -/
def run (x : Bool) : List Bool → Bool
  | [] => x
  | y :: ys => run (x ^^ y) ys

theorem shift (x : Bool) (ys : List Bool) :
    run x ys = (x ^^ run false ys) := by
  induction ys generalizing x with
  | nil => cases x <;> rfl
  | cons y ys ih =>
    rw [run, run, ih, ih (false ^^ y)]
    cases x <;> cases y <;> cases run false ys <;> rfl

theorem meet (x : Bool) (ys zs : List Bool) :
    (run x ys ^^ run x zs) = (run false ys ^^ run false zs) := by
  rw [shift x ys, shift x zs]
  cases x <;> cases run false ys <;> cases run false zs <;> rfl

/-- Reuse y as a wire and compute the replacement with one gate per
    member of ys. The optional complement is free. -/
theorem force (bit y : Bool) (ys : List Bool) :
    run (bit ^^ run y ys) (y :: ys) = bit := by
  rw [shift _ (_ :: _), run]
  rw [show (false ^^ y) = y by cases y <;> rfl]
  cases bit <;> cases run y ys <;> rfl

theorem net (xs : List Bool) (old new : Nat)
    (charge : new + (xs.length + 1) + 2 ≤ old + xs.length) :
    new + 3 ≤ old := by omega

/-- One gate on an unbranched path. The first argument is the path
    input and the second the independent side signal, in two contexts. -/
structure Stage where
  op : Bool → Bool → Bool
  side : Bool → Bool

def suffix (ctx : Bool) (x : Bool) : List Stage → Bool
  | [] => x
  | g :: gs => suffix ctx (g.op x (g.side ctx)) gs

theorem unchanged (gs : List Stage)
    (h : ∀ g ∈ gs, g.side false = g.side true) (x : Bool) :
    suffix false x gs = suffix true x gs := by
  induction gs generalizing x with
  | nil => rfl
  | cons g gs ih =>
    rw [suffix, suffix, h g (by simp)]
    exact ih (fun a ha => h a (List.mem_cons_of_mem _ ha)) _

/-- The two possible values at V in the first context exhaust the
    Boolean alphabet. If their images coincide but the images of two
    values in the second context differ, a side signal changes strictly
    in the suffix. The conclusion includes the empty suffix case. -/
theorem afterProducer (gs : List Stage) (a b c d : Bool) (surj : a ≠ b)
    (collapse : suffix false a gs = suffix false b gs)
    (varies : suffix true c gs ≠ suffix true d gs) :
    ∃ g ∈ gs, g.side false ≠ g.side true := by
  apply Classical.byContradiction
  intro h
  have same : ∀ g ∈ gs, g.side false = g.side true := by
    intro g hg
    exact Classical.byContradiction (fun ne => h ⟨g, hg, ne⟩)
  rw [unchanged gs same a, unchanged gs same b] at collapse
  apply varies
  cases a <;> cases b <;> cases c <;> cases d <;>
    first | rfl | exact collapse | exact collapse.symm | exact (surj rfl).elim

#print axioms meet
#print axioms force
#print axioms net
#print axioms unchanged
#print axioms afterProducer
end ChainCheck

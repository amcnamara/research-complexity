import Std

/- Unfold only the NOT gates. A query names the Boolean input to a NOT
   as a function of the input and the previous fixed NOT outputs, most
   recent first. Every such function is positive in the input with those
   outputs fixed. The circuit itself can still share every AND/OR. -/
namespace FrozenTrace

variable {X : Type}
abbrev Read (X : Type) := X → List Bool → Bool

def rank : List (Read X) → X → List Bool → Nat
  | [], _, _ => 0
  | g :: gs, x, hist =>
    let z := g x hist
    z.toNat * 2^gs.length + rank gs x ((!z) :: hist)

def eval (output : Read X) : List (Read X) → X → List Bool → Bool
  | [], x, hist => output x hist
  | g :: gs, x, hist => eval output gs x ((!(g x hist)) :: hist)

/-- The positive replacement on variable input y. Input x and every
    branch it takes are constants of this replacement. -/
def replay (output : Read X) : List (Read X) → X → X → List Bool → Bool
  | [], _, y, hist => output y hist
  | g :: gs, x, y, hist =>
    if g x hist then replay output gs x y (false :: hist)
    else g y hist || replay output gs x y (true :: hist)

def respects (x y : X) (g : Read X) :=
  ∀ hist, g x hist = true → g y hist = true

theorem bounded (gs : List (Read X)) (x : X) (hist : List Bool) :
    rank gs x hist < 2^gs.length := by
  induction gs generalizing hist with
  | nil => simp [rank]
  | cons g gs ih =>
    have next := ih ((!(g x hist)) :: hist)
    cases e : g x hist <;> simp [rank, e, Nat.pow_succ] at * <;> omega

theorem change (gs : List (Read X)) (output : Read X) (x y : X)
    (mono : ∀ g ∈ gs, respects x y g) (hist : List Bool) :
    rank gs x hist ≤ rank gs y hist ∧
    (replay output gs x y hist = true ↔
     rank gs x hist < rank gs y hist ∨ eval output gs y hist = true) := by
  induction gs generalizing hist with
  | nil => simp [rank, replay, eval]
  | cons g gs ih =>
    have next := ih (fun h hh => mono h (by simp [hh]))
    cases ex : g x hist with
    | true =>
      have ey := mono g (by simp) hist ex
      simpa [rank, replay, eval, ex, ey] using next (false :: hist)
    | false =>
      cases ey : g y hist with
      | false => simpa [rank, replay, eval, ex, ey] using next (true :: hist)
      | true =>
        have step := bounded gs x (true :: hist)
        have lt : rank (g :: gs) x hist < rank (g :: gs) y hist := by
          simp [rank, ex, ey]
          omega
        exact ⟨Nat.le_of_lt lt, by simp [replay, ex, ey, lt]⟩

theorem positive (gs : List (Read X)) (output : Read X) (base x y : X)
    (mono : ∀ g ∈ gs, respects x y g) (final : respects x y output) (hist : List Bool) :
    replay output gs base x hist = true → replay output gs base y hist = true := by
  induction gs generalizing hist with
  | nil => exact final hist
  | cons g gs ih =>
    have next := ih (fun h hh => mono h (by simp [hh]))
    cases ex : g base hist with
    | true => simpa only [replay, ex, if_true] using next (false :: hist)
    | false =>
      simp only [replay, ex, Bool.false_eq_true, if_false, Bool.or_eq_true]
      exact Or.imp (mono g (by simp) hist) (next (true :: hist))

#print axioms bounded
#print axioms change
#print axioms positive
end FrozenTrace

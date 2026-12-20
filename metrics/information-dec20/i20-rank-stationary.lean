import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace StationaryRank

/-- Numeric value of a least significant digit first list. -/
def val : List ℝ → ℝ
  | [] => 0
  | b :: bs => b + 2 * val bs

/-- Coordinate action of A on (w,t) with t = 1. -/
def addDigit (x b : ℝ) : ℝ := 2*x + b

/-- Coordinate action of B on (w,t). -/
def subDigit (p : ℝ × ℝ) (b : ℝ) : ℝ × ℝ := (p.1 - b*p.2, 2*p.2)

theorem build (ds : List ℝ) : ds.reverse.foldl addDigit 0 = val ds := by
  induction ds with
  | nil => simp [val]
  | cons b bs ih =>
    simp only [List.reverse_cons, List.foldl_append, ih, List.foldl_cons,
      List.foldl_nil, addDigit, val]
    ring

theorem subtract (ds : List ℝ) (x t : ℝ) :
    ds.foldl subDigit (x,t) = (x - val ds*t, 2^ds.length*t) := by
  induction ds generalizing x t with
  | nil => simp [val]
  | cons b bs ih =>
    rw [List.foldl_cons, subDigit, ih, List.length_cons, pow_succ, val]
    congr 1 <;> ring

/-- A digits most significant first, then B digits least significant first. -/
theorem witness (xs as_ : List ℝ) :
    as_.foldl subDigit (xs.reverse.foldl addDigit 0,1) =
    (val xs - val as_, 2^as_.length) := by
  rw [build, subtract, mul_one, mul_one]

#print axioms witness
end StationaryRank

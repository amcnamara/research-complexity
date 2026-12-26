import Std

/-! Per-draw inequalities along the six observed levels, and the
    common-threshold construction for a pair of integer counts. -/

namespace GuardProfile

/-- The guard is positive. For ordered inputs and a fixed guard value
the answer is positive too. Encode the two observed bits as integers. -/
theorem edge (g g' y y' : Bool)
    (hg : g → g') (fixed : g = g' → y → y') :
    (g.toNat : Int) ≤ g'.toNat ∧
    (g.toNat : Int) + y.toNat ≤ (g'.toNat : Int) + y'.toNat := by
  cases g <;> cases g' <;> cases y <;> cases y' <;> simp_all

/-- a,b,c are signed answer drops on the three disjoint edges.
    x,y,z are guard values just after those edges, and u,v,w just
    before them. The residual budget covers every other increase. -/
theorem budget (a b c u x v y w z : Int)
    (base : 0 ≤ u) (first : a ≤ x-u) (before₂ : x ≤ v)
    (second : b ≤ y-v) (before₃ : y ≤ w) (third : c ≤ z-w)
    (last : z ≤ 1) :
    a+b+c ≤ 1 ∧
      u+(v-x)+(w-y)+(1-z) ≤ 1-(a+b+c) ∧
      (a+b+c = 1 →
       u = 0 ∧ x = a ∧ v = a ∧ y = a+b ∧ w = a+b ∧ z = 1) := by
  omega

/-- If the expectation is one, the per-draw upper bound is tight for
    every draw of positive mass. This identifies the values even at
    intermediate words on a chain. The fixed interval here is arbitrary. -/
theorem saturatedGap (a b c u x v y w z t : Int)
    (base : 0 ≤ u) (first : a ≤ x-u) (before₂ : x ≤ v)
    (second : b ≤ y-v) (before₃ : y ≤ w) (third : c ≤ z-w)
    (last : z ≤ 1) (full : a+b+c = 1) :
    (0 ≤ t → t ≤ u → t = 0) ∧ (x ≤ t → t ≤ v → t = a) ∧
    (y ≤ t → t ≤ w → t = a+b) ∧ (z ≤ t → t ≤ 1 → t = 1) := by
  have he := (budget a b c u x v y w z base first before₂ second before₃
    third last).2.2 full
  omega

/-- At a threshold indexed from zero, read g, q and the cut of q
    one block higher. -/
def cut (k t : Nat) : Bool := decide (t < k)
def answer (D p g t : Nat) : Bool :=
  cut (g+p-D) t || (cut (g+p) t && !(cut g t))

theorem answerCount (D p g t : Nat) (hp : p ≤ D) :
    (answer D p g t).toNat + (cut g t).toNat =
    (cut (g+p-D) t).toNat + (cut (g+p) t).toNat := by
  by_cases h₁ : t < g+p-D <;> by_cases h₂ : t < g+p <;>
    by_cases h₃ : t < g <;> simp [answer, cut, h₁, h₂, h₃] <;> omega

def count (k : Nat) : (Nat → Bool) → Nat
  | f => match k with
    | 0 => 0
    | n+1 => count n f + (f n).toNat

theorem cutCount (k a : Nat) : count k (cut a) = min k a := by
  induction k with
  | zero => simp [count]
  | succ k ih =>
    rw [count, ih]
    by_cases h : k < a
    · simp [cut, h]; omega
    · simp [cut, h]; omega

theorem addCounts (D p g k : Nat) (hp : p ≤ D) :
    count k (answer D p g) + count k (cut g) =
    count k (cut (g+p-D)) + count k (cut (g+p)) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have step := answerCount D p g k hp
    simp only [count]
    omega

/-- For a grid of denominator D, the common-threshold law recovers
    both prescribed numerators. No assumption on the period of the grid. -/
theorem recover (D p g : Nat) (hp : p ≤ D) (hg : g ≤ D) :
    count D (cut g) = g ∧ count D (answer D p g) = p := by
  have eq := addCounts D p g D hp
  rw [cutCount, cutCount, cutCount] at eq
  rw [cutCount]
  omega

#print axioms edge
#print axioms budget
#print axioms saturatedGap
#print axioms recover
end GuardProfile

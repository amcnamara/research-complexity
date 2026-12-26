import Std

namespace Retain

/- Abstract words ordered by inclusion. The circuit argument instantiates
   'size' by weight and 'step' by the common positive deletion. -/
section Core
variable {W : Type} [LE W] (step : W → W)

def run (x : W) : Nat → W
  | 0 => x
  | i+1 => step (run x i)

theorem runBelow (refl : ∀ a : W, a ≤ a)
    (trans : ∀ {a b c : W}, a ≤ b → b ≤ c → a ≤ c) (down : ∀ x, step x ≤ x) (x : W) (i : Nat) :
    run step x i ≤ x := by
  induction i with
  | zero => exact refl _
  | succ i ih => exact trans (down _) ih

theorem runMono (mono : ∀ x y, x ≤ y → step x ≤ step y)
    {x y : W} (xy : x ≤ y) (i : Nat) :
    run step x i ≤ run step y i := by
  induction i with
  | zero => exact xy
  | succ i ih => exact mono _ _ ih

theorem witness (mono : ∀ x y, x ≤ y → step x ≤ step y)
    {S x : W} (fixed : step S = S) (sub : S ≤ x) (i : Nat) :
    S ≤ run step x i := by
  induction i with
  | zero => exact sub
  | succ i ih =>
    have inc := mono S _ ih
    rw [fixed] at inc
    exact inc

omit [LE W] in
theorem stable (size : W → Nat)
    (drop : ∀ x, step x ≠ x → size (step x) < size x)
    (x : W) (m : Nat) (bound : size x ≤ m) :
    step (run step x m) = run step x m := by
  have alt : ∀ i, step (run step x i) = run step x i ∨
                      size (run step x i) + i ≤ size x := by
    intro i
    induction i with
    | zero => right; simp [run]
    | succ i ih =>
      rcases ih with eq | l
      · left; rw [run, eq]; exact eq
      · by_cases eq : step (run step x i) = run step x i
        · left; rw [run, eq]; exact eq
        · have lt := drop _ eq
          right; rw [run]; omega
  rcases alt m with eq | l
  · exact eq
  · apply Classical.byContradiction
    intro ne
    have := drop _ ne
    omega
end Core

def clip (m s q a : Nat) (b : Bool) :=
  decide (q+a > m+s) || (decide (q+a ≥ m) && b)

theorem low (m s q t a u : Nat) (b : Bool)
    (start : t + u = m) (sub : q ≤ t)
    (hit : clip m s q a b = true) : u ≤ a := by
  by_cases lt : a < u
  · simp [clip, show ¬q+a > m+s by omega, show ¬q+a ≥ m by omega] at hit
  · omega

/- The head is tested on signs at u. At v the actual negative child
   must be high whenever that sign was high. -/
theorem overflow (m r s ell t w q u v : Nat) (a : Nat → Nat) (b : Bool)
    (start : t+u = m) (endpoint : w+v = m+r) (loss : w ≤ q+ell)
    (gap : t+s+ell < w ∧ w+s+ell < t+2*r)
    (ordered : u ≤ v → a u ≤ a v)
    (rate : v ≤ u → a u ≤ a v + 2*(u-v))
    (sign : a u ≥ u) : clip m s q (a v) b = true := by
  have high : q + a v > m+s := by
    by_cases h : u ≤ v
    · have := ordered h
      omega
    · have := rate (by omega)
      omega
  simp [clip, high]

theorem rankCut (i block : Nat) (early answer localBit : Bool)
    (h : i = block → (early || localBit) = answer) :
    (decide (i < block) || (decide (i ≤ block) && (early || localBit))) =
    decide (2*i+1 ≤ 2*block+answer.toNat) := by
  have one : answer.toNat ≤ 1 := by cases answer <;> decide
  by_cases lt : i < block
  · simp [lt, show 2*i+1 ≤ 2*block+answer.toNat by omega]
  by_cases gt : block < i
  · simp [lt, show ¬i ≤ block by omega, show ¬2*i+1 ≤ 2*block+answer.toNat by omega]
  have eq : i = block := by omega
  rw [h eq]
  subst block
  cases answer <;> simp

#print axioms runBelow
#print axioms runMono
#print axioms witness
#print axioms stable
#print axioms low
#print axioms overflow
#print axioms rankCut
end Retain

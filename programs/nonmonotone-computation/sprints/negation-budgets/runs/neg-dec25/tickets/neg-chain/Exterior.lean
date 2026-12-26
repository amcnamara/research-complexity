import Std

/-! Ordered scores on two exterior chains. Width here counts available
    integer records, including zero. Circuit extraction is a separate step. -/

namespace Exterior

structure Point where
  bit : Bool
  rank : Nat

def score (x : Point) := 2*x.rank + x.bit.toNat
def fall (x y : Bool) : Nat := if x && !y then 1 else 0

/-- A weakly increasing score walk, indexed by edges and output falls. -/
inductive Walk : Point → Point → Nat → Nat → Prop where
  | start (x : Point) : Walk x x 0 0
  | step {x y z : Point} {n k : Nat} (w : Walk x y n k) (h : score y ≤ score z) :
      Walk x z (n+1) (k + fall y.bit z.bit)

theorem tally {x y : Point} {n k : Nat} (w : Walk x y n k) :
    x.rank + k ≤ y.rank ∧ 2*k + y.bit.toNat ≤ n + x.bit.toNat := by
  induction w with
  | start => omega
  | @step y z n k _ h ih =>
    unfold score at h
    cases hy : y.bit <;> cases hz : z.bit <;>
      simp [hy, hz, fall] at * <;> omega

/-- The alternating walk simultaneously minimizes the rank charge
    for its falls and maximizes the number of bit changes. -/
theorem alternate (x : Point) (n : Nat) :
    ∃ y k, Walk x y n k ∧ x.rank + k = y.rank ∧ 2*k + y.bit.toNat = n + x.bit.toNat := by
  induction n with
  | zero => exact ⟨x, 0, .start x, by omega, by omega⟩
  | succ n ih =>
    obtain ⟨y, k, w, hr, hb⟩ := ih
    let z : Point := ⟨!y.bit, y.rank + fall y.bit (!y.bit)⟩
    have h : score y ≤ score z := by
      cases hy : y.bit <;> simp [score, z, hy, fall] <;> omega
    refine ⟨z, _, w.step h, ?_, ?_⟩
    · simp [z, ← hr, Nat.add_assoc]
    · cases hy : y.bit <;> simp [z, hy, fall] at * <;> omega

/-- Integer ceiling of half of m plus the initial bit minus the final bit. -/
def residual (m : Nat) (first last : Bool) : Nat :=
  (m + first.toNat + (1 - last.toNat)) / 2

theorem exteriorBound {x lo hi y : Point} {a b A B m M : Nat}
    (pre : Walk x lo a A) (post : Walk hi y b B)
    (length : a + m + b + 1 ≤ 2*M) :
    A + B + residual m lo.bit hi.bit ≤ M := by
  have h := (tally pre).2
  have j := (tally post).2
  unfold residual
  cases hx : x.bit <;> cases ht : hi.bit <;>
    simp [hx, ht] at * <;> omega

/-- With at least one padding bit the bound is attained. The core's
    rank span r is arbitrary, the two walks need no common interior. -/
theorem sharp {m t M : Nat} (positive : 0 < t) (size : m+t+1 = 2*M)
    (first last : Bool) (r : Nat) :
    ∃ a b A B y, a+b = t ∧
      Walk ⟨true, 0⟩ ⟨first, A⟩ a A ∧ Walk ⟨last, A+r⟩ y b B ∧
      y.rank = A+r+B ∧ A+B+residual m first last = M := by
  let a := 1 - first.toNat
  have pre : Walk ⟨true, 0⟩ ⟨first, a⟩ a a := by
    cases first
    · exact Walk.step (Walk.start _) (by decide)
    · exact Walk.start _
  obtain ⟨y, B, post, hr, hb⟩ := alternate ⟨last, a+r⟩ (t-a)
  refine ⟨a, t-a, a, B, y, ?_, pre, post, hr.symm, ?_⟩
  · cases first <;> simp [a] <;> omega
  · cases first <;> cases last <;> cases hy : y.bit <;>
      simp [residual, a, hy] at * <;> omega

/-- Crop an arbitrary common score at the two ends. The rank at each
    core point can be translated by the same A without underflow.
    R counts records. The lower inequality also preserves every score cut. -/
theorem crop {x lo hi y : Point} {a b A B R : Nat}
    (pre : Walk x lo a A) (post : Walk hi y b B) (budget : y.rank < R)
    {X : Type} (core : X → Point)
    (between : ∀ i, score lo ≤ score (core i) ∧ score (core i) ≤ score hi) :
    ∀ i, (core i).rank - A < R - (A+B) ∧
      score ⟨(core i).bit, (core i).rank - A⟩ + 2*A = score (core i) := by
  intro i
  have left := (tally pre).1
  have right := (tally post).1
  have bounds := between i
  cases hl : lo.bit <;> cases hh : hi.bit <;> cases hc : (core i).bit <;>
    simp [score, hl, hh, hc] at * <;> omega

end Exterior

#print axioms Exterior.tally
#print axioms Exterior.alternate
#print axioms Exterior.exteriorBound
#print axioms Exterior.sharp
#print axioms Exterior.crop

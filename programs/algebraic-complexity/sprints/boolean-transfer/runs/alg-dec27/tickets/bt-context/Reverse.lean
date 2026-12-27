import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Pointwise proof of the simultaneous one-bit restriction identity.
Each slot of a binary node contributes separately, even for equal children.
The existence of the forward and reverse traversals follows from acyclicity
outside this file. Only their defining equations are assumed here. -/
namespace ContextReverse

abbrev K := ZMod 2

inductive Gate (V : Type) where
  | leaf
  | plus (a b : V)
  | times (a b : V)

variable {V : Type}

/-- Weights from the forward values F. Apply a node's two edge weights
to a test function p on child nodes. -/
def transfer (F p : V → K) : Gate V → K
  | .leaf => 0
  | .plus a b => p a + p b
  | .times a b => F b * p a + F a * p b

/-- For a single input label, live marks all gates containing it. At each
live sum the missing children pay their entire original values. -/
def seed (F : V → K) (live : V → Bool) (bit : K) : Gate V → K
  | .leaf => bit
  | .plus a b => (if live a then 0 else F a) + (if live b then 0 else F b)
  | .times _ _ => 0

def onlyLive (live : V → Bool) (p : V → K) (v : V) : K :=
  if live v then p v else 0

/-- G is the result at the modified input. Products cannot have two
live children because their syntactic scopes are disjoint. -/
def validAt (G : V → K) (live : V → Bool) (bit : K) (v : V) : Gate V → Prop
  | .leaf => live v = true → G v = bit
  | .plus a b => live v = (live a || live b) ∧ G v = G a + G b
  | .times a b => live v = (live a || live b) ∧
      ¬(live a = true ∧ live b = true) ∧ G v = G a * G b

theorem localStep (F G : V → K) (live : V → Bool) (bit : K) (v : V) (g : Gate V)
    (same : ∀ i, live i = false → G i = F i)
    (h : validAt G live bit v g) :
    onlyLive live G v =
      (if live v then seed F live bit g else 0) + transfer F (onlyLive live G) g := by
  cases g with
  | leaf =>
    cases hv : live v
    · simp [onlyLive, hv, transfer]
    · simp [onlyLive, hv, transfer, seed, h hv]
  | plus a b =>
    obtain ⟨hv, hg⟩ := h
    cases ha : live a <;> cases hb : live b <;>
      simp_all [onlyLive, seed, transfer, add_comm]
  | times a b =>
    obtain ⟨hv, hx, hg⟩ := h
    cases ha : live a <;> cases hb : live b <;>
      simp_all [onlyLive, seed, transfer, mul_comm]

variable [Fintype V] [DecidableEq V]

def delta (i j : V) : K := if j = i then 1 else 0

theorem transposeStep (F p : V → K) (g : Gate V) :
    (∑ u, transfer F (delta u) g * p u) = transfer F p g := by
  cases g with
  | leaf => simp [transfer]
  | plus a b => simp [transfer, delta, add_mul, Finset.sum_add_distrib]
  | times a b =>
    simp [transfer, delta, add_mul, Finset.sum_add_distrib, mul_assoc, ← Finset.mul_sum]

/-- Sum all incoming messages, including one at the root. -/
def Reverse (node : V → Gate V) (root : V) (F Q : V → K) : Prop :=
  ∀ u, Q u = delta root u + ∑ v, Q v * transfer F (delta u) (node v)

theorem telescope (node : V → Gate V) (root : V) (F Q p s : V → K)
    (rev : Reverse node root F Q)
    (forward : ∀ v, p v = s v + transfer F p (node v)) :
    p root = ∑ v, Q v * s v := by
  have one : (∑ u, Q u * p u) = p root + ∑ v, Q v * transfer F p (node v) := by
    calc
      _ = ∑ u, (delta root u + ∑ v, Q v * transfer F (delta u) (node v)) * p u := by
        exact Finset.sum_congr rfl fun u _ => congrArg (· * p u) (rev u)
      _ = (∑ u, delta root u * p u) +
          ∑ u, ∑ v, Q v * (transfer F (delta u) (node v) * p u) := by
        simp only [add_mul, Finset.sum_add_distrib, Finset.sum_mul, mul_assoc]
      _ = _ := by
        rw [Finset.sum_comm (f := fun u v => Q v * (transfer F (delta u) (node v) * p u))]
        simp [← Finset.mul_sum, transposeStep, delta]
  have two : (∑ u, Q u * p u) = (∑ v, Q v * s v) + ∑ v, Q v * transfer F p (node v) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun v _ => by rw [← mul_add, ← forward v]
  exact add_right_cancel (one.symm.trans two)

/-- The outside coefficients Q are unchanged for every choice of label
and bit satisfying the assumptions. -/
theorem projection (node : V → Gate V) (root : V) (F Q G : V → K)
    (live : V → Bool) (bit : K)
    (start : live root = true) (same : ∀ i, live i = false → G i = F i)
    (valid : ∀ v, validAt G live bit v (node v))
    (rev : Reverse node root F Q) :
    G root = ∑ v, Q v * (if live v then seed F live bit (node v) else 0) := by
  rw [← telescope node root F Q (onlyLive live G)
      (fun v => if live v then seed F live bit (node v) else 0)
      rev (fun v => localStep F G live bit v (node v) same (valid v))]
  simp [onlyLive, start]

#print axioms localStep
#print axioms transposeStep
#print axioms telescope
#print axioms projection

end ContextReverse
